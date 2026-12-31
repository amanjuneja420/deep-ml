def calc_det(matrix: list[list[float]]) -> float:
    n = len(matrix)
    if n==1:
        return matrix[0][0]

    total = 0
    for j in range(n):
        minor = [row[:j] + row[j+1:] for row in matrix[1:]]
        sign  = 1 if j%2==0 else -1
        total += sign*matrix[0][j]*calc_det(minor)
    return total

def calc_det_gaussian_elimination_style(matrix :list[list[float]],tolerance:float) -> float:
    n =len(matrix)
    a = []
    for r in range(n):
        a.append(matrix[r][:])
    
    sign = 1
    for col in range(n):
        pivot_row = -1
        for r in range(col,n):
            if abs(a[r][col] > tolerance):
                pivot_row = r
                break
        if pivot_row==-1:
            return 0.0
        if pivot_row!=col:
            a[col],a[pivot_row] = a[pivot_row],a[col]
            sign = -sign

        for r in range(col+1,n):
            factor = a[r][col]/a[col][col]
            for c in range(col,n):
                a[r][c] -= factor*a[col][c]


    result = sign
    for i in range(n):
        result *= a[i][i]
    return result    


def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """

    trace = 0
    for i in range(len(matrix)):
        trace += matrix[i][i]

    det = calc_det_gaussian_elimination_style(matrix,1e-12)

    return (det,trace)