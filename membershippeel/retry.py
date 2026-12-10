from .identifiers import keys
from .reconcile import reconcile

def retry(layouts,left,right):
    left,right=keys(left),keys(right)
    attempts=[]
    for layout in layouts:
        report=reconcile(layout,left,right)
        attempts.append((layout,report))
        if report.complete:
            break
    return tuple(attempts)
