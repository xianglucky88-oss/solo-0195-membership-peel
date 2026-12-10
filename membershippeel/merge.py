from .result import Difference

def merge(results):
    steps=sum(r.steps for r in results)
    pending=sum(r.remaining for r in results)
    if any(not r.complete for r in results):
        return Difference((),(),pending,steps,'partition_incomplete')
    left=[key for r in results for key in r.left]
    right=[key for r in results for key in r.right]
    if len(set(left+right))!=len(left)+len(right):
        raise ValueError('partition results overlap')
    return Difference(tuple(sorted(left)),tuple(sorted(right)),0,steps,'complete')
