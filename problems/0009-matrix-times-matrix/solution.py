def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:

    if len(a[0]) != len(b):
        return -1

    n = len(a)
    m = len(a[0])
    k = len(b[0])

    c = [[0 for _ in range(k)] for _ in range(n)]
    
    for i in range(n):
        for j in range(k):
            e = 0
            for l in range(m):
                e += a[i][l] * b[l][j]
            c[i][j] = e
    return c