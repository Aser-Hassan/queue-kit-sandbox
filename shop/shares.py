"""One total shared out between people, in whole cents."""


def shares(total_cents, people):
    """`people` parts that add up to the total; the first ones carry the cents left over."""
    if people < 1:
        raise ValueError('somebody has to pay')
    part, left = divmod(total_cents, people)
    return [part + 1] * left + [part] * (people - left)
