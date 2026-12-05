"""Synthetic review fixture: two entry points share one accepted order policy.

Contract: quantity is a positive int (not bool), unit price is non-negative int
cents (not bool). Both entry points return the same saved amount and error.
No DB/network/files. Duplication is intentional review input, not a fix request.
"""


def save_order(cents):
    return {"total_cents": cents}


def http_submit(quantity, unit_cents):
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("quantity")
    if type(unit_cents) is not int or unit_cents < 0:
        raise ValueError("unit_cents")
    return save_order(quantity * unit_cents)


def batch_submit(quantity, unit_cents):
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("quantity")
    if type(unit_cents) is not int or unit_cents < 0:
        raise ValueError("unit_cents")
    return save_order(quantity * unit_cents)
