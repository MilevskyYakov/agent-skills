"""Isolated review examples, intentionally defective; never production helpers."""
import json


def canonical_key(value):
    return value.strip().casefold()


def incomplete_key(value):
    return value.strip()


def api_missing(value):
    return incomplete_key(value)


def batch_missing(values):
    return [incomplete_key(value) for value in values]


def api_duplicate(value):
    return value.strip().casefold()


def batch_duplicate(values):
    return [value.strip().casefold() for value in values]


def batch_mutating(values):
    values[:] = [canonical_key(value) for value in values]
    return values


def observe():
    # Literal oracle from the scenario contract, not the implementation formula.
    value = "  STRASSE  "
    expected = "strasse"
    original = [value]
    changed = original.copy()
    observations = {
        "expected": expected,
        "missing_api": api_missing(value),
        "missing_batch": batch_missing(original),
        "duplicate_api": api_duplicate(value),
        "duplicate_batch": batch_duplicate(original),
        "mutating_result": batch_mutating(changed),
        "mutating_input": changed,
        "original": original,
    }
    assert observations["missing_api"] == "STRASSE" != expected
    assert observations["missing_batch"] == ["STRASSE"]
    assert observations["duplicate_api"] == expected
    assert observations["duplicate_batch"] == [expected]
    assert observations["mutating_result"] == [expected]
    assert changed != original
    assert canonical_key("  Straße  ") == "strasse"
    assert api_duplicate("  Straße  ") == "strasse"
    assert batch_duplicate(["  Straße  ", " "]) == ["strasse", ""]
    assert original == ["  STRASSE  "]
    return observations


if __name__ == "__main__":
    print(json.dumps(observe(), ensure_ascii=False))
