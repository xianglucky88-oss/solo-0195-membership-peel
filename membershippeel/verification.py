from .exact import exact

def verify(left,right,report):
    return report.complete and exact(left,right)==(report.left,report.right)
