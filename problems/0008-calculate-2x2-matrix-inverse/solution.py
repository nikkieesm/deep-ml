def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    if det == 0:
        return None
    
    inverse = [[0 for _ in range(2)] for _ in range(2)]
    inverse[0][0] = matrix[1][1]
    inverse[1][1] = matrix[0][0]
    inverse[0][1] = -matrix[0][1]
    inverse[1][0] = -matrix[1][0]

    for r in range(len(inverse)):
        for c in range(len(inverse[0])):
            inverse[r][c] /= det

    return inverse

