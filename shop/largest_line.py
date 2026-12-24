def largest_line(quantities):
    """The most pieces one line has, 0 for an empty cart."""
    return max(quantities, default=0)
