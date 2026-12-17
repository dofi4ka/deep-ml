def best_slope(xs, ys):
    return sum(xi * yi for xi, yi in zip(xs, ys)) / sum(xi**2 for xi in xs)
