def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    result = []
    for i in range(len(matrix)):
        temp=[]
        for j in range(len(matrix[0])):
            temp.append(scalar*matrix[i][j])
        result.append(temp)

    return result


    pass