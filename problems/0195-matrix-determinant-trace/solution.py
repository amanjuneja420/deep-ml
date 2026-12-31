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

    det = calc_det(matrix)

    return (det,trace)