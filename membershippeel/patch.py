from .identifiers import keys

def apply_left(left,report):
    if not report.complete:
        raise ValueError('incomplete difference')
    original=keys(left)
    if not set(report.left)<=original or original.intersection(report.right):
        raise ValueError('report does not apply to these input IDs')
    return (original-set(report.left))|set(report.right)
