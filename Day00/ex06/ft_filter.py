def ft_filter(function, iterable):
    """'ft_filter'
    Return an iterator yielding/generator those items of iterable for which
    function(item) is true.  If function is None, return the items that
    are true."""
    if function is None:
        return (n for n in iterable if n)
    return (n for n in iterable if function(n))
