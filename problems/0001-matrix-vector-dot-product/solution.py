def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if len(a[0]) != len(b):
        return -1

    l = [0] * len(b)
    for i in range(len(a)):
        l[i] = sum(ai * bi for ai, bi in zip(a[i], b))
    return l