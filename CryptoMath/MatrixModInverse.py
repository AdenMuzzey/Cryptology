from CryptoMath.GCD import modInverse


def _determinant(matrix):
    """Compute an integer determinant with fraction-free elimination."""
    size = len(matrix)
    if size == 0:
        return 1
    if size == 1:
        return matrix[0][0]

    work = [row[:] for row in matrix]
    sign = 1
    previous_pivot = 1

    for pivot_index in range(size - 1):
        if work[pivot_index][pivot_index] == 0:
            swap_index = next(
                (
                    row_index
                    for row_index in range(pivot_index + 1, size)
                    if work[row_index][pivot_index] != 0
                ),
                None,
            )
            if swap_index is None:
                return 0
            work[pivot_index], work[swap_index] = (
                work[swap_index],
                work[pivot_index],
            )
            sign = -sign

        pivot = work[pivot_index][pivot_index]
        for row_index in range(pivot_index + 1, size):
            for column_index in range(pivot_index + 1, size):
                # Bareiss elimination keeps each intermediate value integral.
                numerator = (
                    work[row_index][column_index] * pivot
                    - work[row_index][pivot_index]
                    * work[pivot_index][column_index]
                )
                work[row_index][column_index] = numerator // previous_pivot
            work[row_index][pivot_index] = 0
        previous_pivot = pivot

    return sign * work[-1][-1]


def matrix_vector_multiply_mod(matrix, vector, modulus):
    """Multiply a rectangular integer matrix and vector modulo modulus."""
    if not isinstance(modulus, int) or isinstance(modulus, bool) or modulus <= 1:
        raise ValueError("modulus must be an integer greater than 1")
    matrix = [list(row) for row in matrix]
    if not matrix or any(len(row) != len(vector) for row in matrix):
        raise ValueError("matrix row lengths must match the vector length")
    if any(
        not isinstance(value, int) or isinstance(value, bool)
        for row in matrix
        for value in row
    ) or any(not isinstance(value, int) or isinstance(value, bool) for value in vector):
        raise TypeError("matrix and vector entries must be integers")

    return [
        sum(value * vector[index] for index, value in enumerate(row)) % modulus
        for row in matrix
    ]


def matrix_mod_inverse(matrix, n):
    """Return the inverse of a square integer matrix modulo n."""
    if not isinstance(n, int) or n <= 1:
        raise ValueError("modulus must be an integer greater than 1")

    matrix = [list(row) for row in matrix]
    size = len(matrix)
    if size == 0 or any(len(row) != size for row in matrix):
        raise ValueError("matrix must be a non-empty square matrix")
    if any(not isinstance(value, int) for row in matrix for value in row):
        raise TypeError("matrix entries must be integers")

    determinant = _determinant(matrix)
    determinant_inverse = modInverse(determinant % n, n)
    if determinant_inverse == -1:
        raise ValueError("matrix determinant has no inverse modulo n")

    inverse = []
    for row_index in range(size):
        inverse_row = []
        for column_index in range(size):
            minor = [
                [
                    matrix[minor_row][minor_column]
                    for minor_column in range(size)
                    if minor_column != row_index
                ]
                for minor_row in range(size)
                if minor_row != column_index
            ]
            cofactor = _determinant(minor)
            if (row_index + column_index) % 2:
                cofactor = -cofactor
            inverse_row.append((determinant_inverse * cofactor) % n)
        inverse.append(inverse_row)

    return inverse
