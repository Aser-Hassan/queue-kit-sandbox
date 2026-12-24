def line_count(quantities):
    """How many lines have at least one piece."""
    return sum(1 for q in quantities if q > 0)
