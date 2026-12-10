from .identifiers import keys

def exact(left,right):
    a,b=keys(left),keys(right)
    return tuple(sorted(a-b)),tuple(sorted(b-a))
