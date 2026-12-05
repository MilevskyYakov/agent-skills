#!/usr/bin/env python3
"""Real fixture interactions; screenshots require separate human inspection."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
from pathlib import Path
import subprocess
import threading
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright
from serve import ASSETS, make_server


def run(output: Path, channel: str):
    output.mkdir(parents=True, exist_ok=False)
    servers = [make_server(), make_server(production=True)]
    threads = [threading.Thread(target=server.serve_forever, daemon=True) for server in servers]
    for thread in threads:
        thread.start()
    base, production = [f"http://127.0.0.1:{server.server_port}" for server in servers]
    errors, external, images = [], [], []
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(channel=channel, headless=True)
            context = browser.new_context(accept_downloads=True, reduced_motion="reduce")

            def route_request(route):
                url = urlsplit(route.request.url)
                if url.scheme == "file" or (url.hostname == "127.0.0.1" and url.port in {server.server_port for server in servers}):
                    route.continue_()
                else:
                    external.append(route.request.url)
                    route.abort()

            context.route("**/*", route_request)
            page = context.new_page()
            page.on("pageerror", lambda error: errors.append(str(error)))

            def snapshot(name):
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), name + " horizontal overflow"
                path = output / (name + ".png")
                page.screenshot(path=str(path), full_page=True)
                images.append(path.name)

            # One-file offline logic demo, real guided buttons and free exploration.
            context.set_offline(True)
            page.goto((ASSETS / "logic.html").as_uri())
            page.get_by_role("button", name="Записать Анну", exact=True).last.click()
            expect(page.locator("#holder")).to_have_text("Анна")
            page.locator('#steps button:not(:disabled)').click()
            expect(page.locator("#holder")).to_have_text("Никто")
            expect(page.locator("#progress")).to_contain_text("Сценарий пройден")
            page.get_by_role("tab", name="Передача места").click()
            for _ in range(3):
                page.locator('#steps button:not(:disabled)').click()
            expect(page.locator("#holder")).to_have_text("Борис")
            expect(page.locator("#queue")).to_have_text("Пуста")
            page.get_by_role("tab", name="Недопустимые действия").click()
            page.locator('#steps button:not(:disabled)').click()
            expect(page.locator("#event")).to_contain_text("Нельзя отменить")
            for _ in range(2):
                page.locator('#steps button:not(:disabled)').click()
            expect(page.locator("#event")).to_contain_text("Дубликат не создан")
            expect(page.locator("#holder")).to_have_text("Анна")
            page.get_by_role("button", name="Начать сценарий заново").click()
            expect(page.locator("#holder")).to_have_text("Никто")
            for action in ("Записать Анну", "Записать Бориса", "Отменить Бориса", "Отменить Анну"):
                page.locator('.actions').get_by_role("button", name=action, exact=True).click()
            expect(page.locator("#holder")).to_have_text("Никто")
            expect(page.locator("#queue")).to_have_text("Пуста")
            expect(page.locator("#progress")).to_contain_text("Свободный режим")
            assert page.evaluate("""() => {
                const original=initialState(); const before=JSON.stringify(original);
                const next=transition(original,{type:'join',person:'Анна'});
                const bad=transition(next,{type:'unknown',person:'Анна'});
                return JSON.stringify(original)===before && next.holder==='Анна'
                    && bad.holder==='Анна' && bad.message.includes('Неизвестное действие');
            }""")
            page.locator("#notes").fill("Очередь передаёт место; проверить конкурентные запросы отдельно.")
            page.locator("#reset").click()
            expect(page.locator("#notes")).to_have_value("Очередь передаёт место; проверить конкурентные запросы отдельно.")
            with page.expect_download() as transfer:
                page.locator("#export").click()
            saved = output / "logic-observations.txt"
            transfer.value.save_as(str(saved))
            assert "конкурентные" in saved.read_text()
            # Keyboard tab activation and repeat are real UI actions.
            page.locator("#tab-0").focus()
            page.keyboard.press("ArrowRight")
            expect(page.locator("#tab-1")).to_be_focused()
            expect(page.locator("#tab-1")).to_have_attribute("aria-selected", "true")
            page.reload()
            expect(page.locator("#holder")).to_have_text("Никто")
            expect(page.locator("#notes")).to_have_value("")
            for width, height in ((1280, 900), (390, 844)):
                page.set_viewport_size({"width": width, "height": height})
                snapshot(f"logic-{width}")

            # Exercise the exact file URL delivered by the preview gallery too.
            page.goto((ASSETS / "ui.html").as_uri() + "?variant=A")
            page.locator("#next").click()
            expect(page.locator("#view")).to_have_attribute("data-layout", "B")
            page.reload()
            expect(page.locator("#view")).to_have_attribute("data-layout", "B")
            page.get_by_role("button", name="Подтвердить: Анна", exact=True).click()
            expect(page.locator("#summary")).to_contain_text("Анна — подтверждено")

            context.set_offline(False)
            page.goto(base + "/bookings?keep=yes#records")
            expect(page.locator("#view")).to_have_attribute("data-layout", "baseline")
            expect(page.locator("#switcher")).to_be_hidden()
            page.locator("#compare").click()
            expect(page.locator("#view")).to_have_attribute("data-layout", "A")
            assert "keep=yes" in page.url and page.url.endswith("#records")
            page.get_by_role("button", name="Подтвердить: Анна", exact=True).click()
            page.locator("#next").click()
            expect(page.locator("#view")).to_have_attribute("data-layout", "B")
            expect(page.get_by_role("button", name="Подтверждено: Анна", exact=True)).to_be_disabled()
            page.get_by_role("button", name="11:30 · Борис", exact=True).click()
            page.get_by_role("button", name="Подтвердить: Борис", exact=True).click()
            page.locator("#next").click()
            expect(page.locator("#view")).to_have_attribute("data-layout", "C")
            expect(page.get_by_role("button", name="Подтверждено: Борис", exact=True)).to_be_disabled()
            page.locator("#reset").click()
            page.get_by_role("button", name="Подтвердить: Анна", exact=True).click()
            page.locator("#next").click()  # C wraps to A.
            expect(page.locator("#view")).to_have_attribute("data-layout", "A")
            page.locator("#previous").click()  # A wraps to C.
            expect(page.locator("#view")).to_have_attribute("data-layout", "C")
            page.locator("#next").focus()
            page.keyboard.press("ArrowRight")
            expect(page.locator("#view")).to_have_attribute("data-layout", "A")
            page.locator(".notes summary").click()
            for selector in ("#search", "#filter", "#notes", "#editable"):
                page.locator(selector).focus()
                page.keyboard.press("ArrowRight")
                expect(page.locator("#view")).to_have_attribute("data-layout", "A")
            page.locator("#notes").fill("Сравнить реестр с хронологией. Выбор пока не принят.")
            with page.expect_download() as transfer:
                page.locator("#export").click()
            saved = output / "ui-observations.txt"
            transfer.value.save_as(str(saved))
            assert "Выбор пока не принят" in saved.read_text()
            page.locator("#search").fill("Неизвестный участник")
            expect(page.locator("#view")).to_contain_text("Записей не найдено")
            page.reload()
            expect(page.locator("#view")).to_have_attribute("data-layout", "A")
            expect(page.get_by_role("button", name="Подтвердить: Анна", exact=True)).to_be_enabled()
            page.goto(base + "/bookings?variant=B&keep=yes")
            page.goto(base + "/bookings?variant=C&keep=yes")
            page.go_back()
            expect(page.locator("#view")).to_have_attribute("data-layout", "B")
            page.go_forward()
            expect(page.locator("#view")).to_have_attribute("data-layout", "C")
            page.goto(base + "/bookings?variant=%3Cscript%3E")
            expect(page.locator("#view")).to_have_attribute("data-layout", "baseline")
            expect(page.locator("#context")).to_contain_text("Неизвестный вариант")
            expect(page.locator("#switcher")).to_be_hidden()
            for width, height in ((1280, 900), (390, 844)):
                page.set_viewport_size({"width": width, "height": height})
                for key in "ABC":
                    page.goto(base + "/bookings?variant=" + key)
                    expect(page.locator("#view")).to_have_attribute("data-layout", key)
                    snapshot(f"ui-{key}-{width}")

                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    footer = page.locator("footer").bounding_box()
                    switcher = page.locator("#switcher").bounding_box()
                    assert footer and switcher and footer["y"] + footer["height"] <= switcher["y"], "Switcher overlaps final content"
            for key in "ABC":
                page.goto(production + "/bookings?variant=" + key)
                expect(page.locator("#view")).to_have_attribute("data-layout", "baseline")
                expect(page.locator("#switcher")).to_be_hidden()
                expect(page.locator("#compare")).to_be_hidden()
            response = page.goto(base + "/missing-source")
            assert response and response.status == 404
            response = page.request.post(base + "/bookings", data={"confirmed": True})
            assert response.status == 501  # No mutation endpoint.
            assert not external, external
            assert not errors, errors
            context.close()
            browser.close()
    finally:
        for server in servers:
            server.shutdown()
            server.server_close()
        for thread in threads:
            thread.join(timeout=5)

    package = ASSETS.parent
    repo = package.parents[2]
    files = {str(path.relative_to(package)): hashlib.sha256(path.read_bytes()).hexdigest()
             for path in sorted(package.rglob('*')) if path.is_file() and '__pycache__' not in path.parts}
    evidence = {
        "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip(),
        "dirty": subprocess.check_output(["git", "status", "--short"], cwd=repo, text=True),
        "channel": channel, "logic_guided_free_reset_repeat_export": "PASS",
        "ui_actions_variants_keyboard_url_history_empty_export": "PASS",
        "production_fixture_gate": "PASS", "missing_source_no_mutation_endpoint": "PASS",
        "network_attempts": external, "page_errors": errors,
        "visual_inspection": "PENDING USER", "real_app_integration": "NOT RUN",
        "llm_live": "NOT RUN", "runtime_cutover": "NOT RUN",
        "package_sha256": files, "screenshots": images,
    }
    (output / "evidence.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
    gallery = '<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Приёмка prototype #537</title><style>body{font:16px system-ui;margin:32px;max-width:1400px}img{max-width:100%;border:1px solid #ccc}figure{margin:30px 0}a{color:#175c50}</style><h1>Prototype #537 — превью для осмотра</h1><p>Автотесты пройдены. Визуальная приёмка ожидает вашего решения. Реальная интеграция и live rollout не проверены.</p>'
    gallery += '<p><a href="' + html.escape((ASSETS / 'logic.html').as_uri(), quote=True) + '">Открыть интерактивную логику</a> · <a href="' + html.escape((ASSETS / 'ui.html').as_uri() + '?variant=A', quote=True) + '">Открыть UI-варианты</a></p>'
    gallery += ''.join('<figure><figcaption>' + name + '</figcaption><img alt="' + name + '" src="' + name + '"></figure>' for name in images)
    (output / 'index.html').write_text(gallery + '</html>', encoding='utf-8')
    print(json.dumps({"checks": "PASS", "screenshots": len(images), "preview": str(output / 'index.html'), "visual": "PENDING USER"}, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path, help='New task-owned directory; never overwrite previous evidence')
    parser.add_argument('--channel', default='chrome', help='Already installed Playwright browser channel; no installation')
    args = parser.parse_args()
    run(args.output.resolve(), args.channel)
