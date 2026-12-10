from .change import change
from .purity import pure
from .queue import Queue
from .residual import residual
from .result import Difference

def decode(sketch, step_limit=None):
    if step_limit is None:
        step_limit=sketch.layout.width
    if type(step_limit) is not int or step_limit<0:
        raise ValueError('invalid step limit')
    layout=sketch.layout
    cells=list(sketch.cells)
    queue=Queue(i for i,c in enumerate(cells) if pure(layout,c,i))
    found={}
    while queue and len(found)<step_limit:
        index=queue.pop()
        cell=cells[index]
        if not pure(layout,cell,index):
            continue
        if cell.key in found:
            return Difference((),(),residual(cells),len(found),'inconsistent')
        found[cell.key]=cell.count
        for i in change(cells,layout,cell.key,-cell.count):
            if pure(layout,cells[i],i):
                queue.push(i)
    remaining=residual(cells)
    if remaining:
        return Difference((),(),remaining,len(found),'budget' if queue else 'residual')
    return Difference(tuple(sorted(k for k,v in found.items() if v>0)),tuple(sorted(k for k,v in found.items() if v<0)),0,len(found),'complete')
