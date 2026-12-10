from .setup import Layout

def candidates(widths,seeds,degree=3):
    seeds=tuple(seeds)
    for width in widths:
        for seed in seeds:
            yield Layout(width,degree,seed)
