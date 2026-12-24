def smallest_line(quantities):
    """The fewest pieces one line has, 0 for an empty cart."""
    return min(quantities, default=0)
