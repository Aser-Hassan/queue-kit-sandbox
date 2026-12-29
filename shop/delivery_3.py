"""The delivery cost of an order, in whole cents."""


def delivery(subtotal_cents, free_from_cents=5000, cost_cents=499):
    """`cost_cents`, or nothing from `free_from_cents` on."""
    return 0 if subtotal_cents >= free_from_cents else cost_cents
