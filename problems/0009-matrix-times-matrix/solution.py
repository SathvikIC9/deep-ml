def matrixmul(a:list[list[int|float]],b:list[list[int|float]])-> list[list[int|float]]:
    c = []
    if len(a[0])!=len(b):
        return -1
    for i in range(len(a)):
        rows=[]
        for j in range(len(b[0])):
            temp=0
            for k in range(len(b)):
                temp+=(a[i][k]*b[k][j])
            rows.append(temp)
        c.append(rows)

    return c