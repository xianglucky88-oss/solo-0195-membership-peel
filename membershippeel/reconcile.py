from .decode import decode
from .difference import difference
from .encoding import encode

def reconcile(layout,left,right,step_limit=None):
    return decode(difference(encode(layout,left),encode(layout,right)),step_limit)
