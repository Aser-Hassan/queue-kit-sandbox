def piece_count(quantities):
    """How many pieces all lines have together."""
    return sum(q for q in quantities if q > 0)
