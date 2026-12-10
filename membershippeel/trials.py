from .identifiers import keys
from .reconcile import reconcile
from .verification import verify

def trials(layouts,left,right):
    left,right=keys(left),keys(right)
    return tuple((layout,verify(left,right,reconcile(layout,left,right))) for layout in layouts)
