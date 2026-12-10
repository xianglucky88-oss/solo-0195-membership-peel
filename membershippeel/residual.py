def residual(cells):
    return sum(not cell.empty for cell in cells)
