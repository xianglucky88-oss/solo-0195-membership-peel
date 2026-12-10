def balance(sketch):
    total=sum(cell.count for cell in sketch.cells)
    if total%sketch.layout.degree:
        raise ValueError('signed mass disagrees with placement degree')
    return total//sketch.layout.degree
