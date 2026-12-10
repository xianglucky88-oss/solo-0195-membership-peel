def keys(values):
    result=set()
    for value in values:
        if type(value) is not int or not 0 <= value < 2**64:
            raise ValueError('sample identifiers must be uint64 values')
        result.add(value)
    return frozenset(result)
