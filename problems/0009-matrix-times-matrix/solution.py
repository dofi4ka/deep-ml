def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1

    b_t = [[b[i][j] for i in range(len(b))] for j in range(len(b[0]))]
    
    return [[sum(ai * bi for ai, bi in zip(c, r)) for c in b_t] for r in a]