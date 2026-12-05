#!/usr/bin/env python3
"""Single-use native Hermes transfer receipt. No daemon, scheduler or permission override."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile


REQUIRED_SECTIONS = (
    "Next-session objective", "Current state and honest boundary", "Authority", "Transfer ownership",
    "Source and observed handles", "Checks already run", "Read first",
    "Accepted decisions — do not reopen", "Unresolved questions and blockers",
    "Suggested skills", "First safe action", "Verification signal", "Safety",
)


def session_id():
    value = os.environ.get("HERMES_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", value):
        raise ValueError("Native HERMES_SESSION_ID required; do not invent one")
    return value


def private_write(path, text):
    with path.open("x", encoding="utf-8") as stream:
        os.chmod(path, 0o600)
        stream.write(text)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@contextmanager
def locked(directory):
    # The lock inode stays fixed; only state.json is atomically replaced.
    with (directory / "lock").open("r+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = json.loads((directory / "state.json").read_text(encoding="utf-8"))
        yield state
        fd, name = tempfile.mkstemp(prefix="state-", dir=directory)
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(state, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, directory / "state.json")


def prepare(document, cwd):
    parent = session_id()
    document, cwd = Path(document).resolve(strict=True), Path(cwd).resolve(strict=True)
    if not cwd.is_dir():
        raise ValueError("Working directory required")
    text = document.read_text(encoding="utf-8")
    headings = set(re.findall(r"^## (.+)$", text, re.M))
    missing = set(REQUIRED_SECTIONS) - headings
    if missing:
        raise ValueError("Missing handoff sections: " + ", ".join(sorted(missing)))
    template = Path(__file__).resolve().parents[1] / "provenance/handoff_create/templates/session-handoff-template.md"
    placeholders = re.findall(r"<[^\n<>]+>", template.read_text(encoding="utf-8"))
    if any(placeholder in text for placeholder in placeholders):
        raise ValueError("Replace template placeholders before preparing")
    # Semantics and redaction are the caller's responsibility, not a keyword heuristic.
    base = Path(tempfile.gettempdir()).resolve()
    if base == cwd or cwd in base.parents:
        raise ValueError("OS temporary directory must be outside the worktree")
    directory = Path(tempfile.mkdtemp(prefix="hermes-handoff-", dir=base))
    private_write(directory / "handoff.md", text)
    private_write(directory / "lock", "")
    state = {
        "phase": "prepared", "parent_session": parent, "child_session": None,
        "cwd": str(cwd), "profile_home": os.environ.get("HERMES_HOME", ""),
        "document_sha256": digest(directory / "handoff.md"),
        "pid": None, "exit_code": None,
    }
    private_write(directory / "state.json", json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    return directory


def claim(directory):
    child = session_id()
    with locked(directory) as state:
        if child == state["parent_session"]:
            raise ValueError("Old executor cannot claim the fresh session")
        if str(Path.cwd().resolve()) != state["cwd"]:
            raise ValueError("Worktree mismatch; no ownership transfer")
        if digest(directory / "handoff.md") != state["document_sha256"]:
            raise ValueError("Handoff changed; no ownership transfer")
        if state["phase"] == "claimed" and state["child_session"] == child:
            return dict(state)
        if state["phase"] != "starting":
            raise ValueError("Transfer is not awaiting a new owner")
        state.update(phase="claimed", child_session=child)
        return dict(state)


def run(directory, *, model, provider, reasoning, launch_authorized=False, writers_cleared=False):
    if not launch_authorized or not writers_cleared:
        raise ValueError("Explicit launch authority and verified stopped writers required")
    if not all(value.strip() and not value.startswith("-") for value in (model, provider, reasoning)):
        raise ValueError("Explicit current model, provider and reasoning required")
    executable = shutil.which("hermes")
    if not executable:
        raise ValueError("Installed native Hermes unavailable; no installation or fallback")
    with locked(directory) as state:
        if state["phase"] != "prepared":
            raise ValueError("Launch already attempted; inspect receipt and process, do not retry")
        if state["parent_session"] != session_id():
            raise ValueError("Only the recorded parent may release ownership")
        if state["profile_home"] != os.environ.get("HERMES_HOME", ""):
            raise ValueError("Profile changed; new approval required")
        if not Path(state["cwd"]).is_dir():
            raise ValueError("Worktree unavailable")
        if digest(directory / "handoff.md") != state["document_sha256"]:
            raise ValueError("Handoff changed; revalidate before launch")
        command = shlex.join([sys.executable, str(Path(__file__).resolve()), "claim", str(directory)])
        prompt = (
            "Continue only the accepted task described below. This is a fresh Hermes session.\n"
            "Before any task mutation, read the handoff and recheck its permissions, sources, "
            "worktree and pending gates. Discussion stays discussion; this transfer grants no new work.\n"
            "Then use terminal in the recorded worktree to claim ownership with this exact command:\n"
            + command + "\n"
            "If claim fails, STOP; do not edit task files, reset the receipt or launch another executor.\n"
            "If it succeeds, report the native session ID and continue only the permitted remaining work.\n"
            "Do not reconstruct undocumented permissions. Denied/timed-out actions remain blocked.\n\n"
            + (directory / "handoff.md").read_text(encoding="utf-8")
        )
        private_write(directory / "prompt.md", prompt)
        state.update(phase="starting", model=model, provider=provider, reasoning=reasoning)
        cwd = state["cwd"]
    # Once starting is recorded, a crash is ambiguous and must never cause an automatic second launch.
    # A fresh CLI must not inherit the old TUI/chat routing or session identity.
    # Keep provider/profile and approval settings unchanged.
    environment = {key: value for key, value in os.environ.items()
                   if not key.startswith("HERMES_SESSION_") and key != "HERMES_UI_SESSION_ID"}
    environment["TERMINAL_CWD"] = cwd
    argv = [executable, "chat", "--cli", "--oneshot", "--pass-session-id",
            "--model", model, "--provider", provider, "--reasoning", reasoning,
            "--query-file", str(directory / "prompt.md")]
    try:
        child = subprocess.Popen(argv, cwd=cwd, env=environment, stdin=subprocess.DEVNULL)
    except OSError:
        with locked(directory) as state:
            state["phase"] = "launch_failed"
        raise
    with locked(directory) as state:
        state["pid"] = child.pid
    print(json.dumps({"attempt": "started", "pid": child.pid, "receipt": str(directory)}, ensure_ascii=False), flush=True)
    code = child.wait()
    with locked(directory) as state:
        state["exit_code"] = code
        state["phase"] = ("exited" if code == 0 else "failed") if state["child_session"] else "unconfirmed"
    # Native exit zero without the claim is not a successful transfer.
    return code if code else (0 if state["child_session"] else 1)


def status(directory):
    # Atomic replacement makes a read safe without rewriting the receipt.
    return json.loads((directory / "state.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    create = commands.add_parser("prepare")
    create.add_argument("document", type=Path)
    create.add_argument("--cwd", required=True, type=Path)
    for name in ("run", "claim", "status"):
        command = commands.add_parser(name)
        command.add_argument("directory", type=Path)
        if name == "run":
            for option in ("model", "provider", "reasoning"):
                command.add_argument("--" + option, required=True)
            command.add_argument("--launch-authorized", action="store_true")
            command.add_argument("--writers-cleared", action="store_true")
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            print(prepare(args.document, args.cwd))
        else:
            directory = args.directory.resolve(strict=True)
            if args.action == "run":
                return run(directory, model=args.model, provider=args.provider, reasoning=args.reasoning,
                           launch_authorized=args.launch_authorized, writers_cleared=args.writers_cleared)
            print(json.dumps(claim(directory) if args.action == "claim" else status(directory), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError) as error:
        print(f"Transfer blocked: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
