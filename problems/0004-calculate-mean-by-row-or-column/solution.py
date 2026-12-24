def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    n = len(matrix)
    m = len(matrix[0])
    mean_row = []
    mean_col = []
    for row in matrix:
        sum = 0
        cnt = 0
        for ele in row:
            sum += ele
            cnt += 1
        mean_row.append(sum/cnt)
    
    for j in range(m):
        sum = 0
        cnt = 0
        for i in range(n):
            sum += matrix[i][j]
            cnt += 1
        mean_col.append(sum/cnt)

    if mode=='row':
        return mean_row

    return mean_col 
    
    