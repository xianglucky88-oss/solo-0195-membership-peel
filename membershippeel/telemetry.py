from collections import Counter

def occupancy(sketch):
    counts=Counter(cell.count for cell in sketch.cells)
    return tuple(sorted(counts.items()))
