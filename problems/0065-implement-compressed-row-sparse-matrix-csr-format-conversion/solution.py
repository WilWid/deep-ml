import numpy as np

def compressed_row_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix to its Compressed Row Sparse (CSR) representation.

    :param dense_matrix: 2D list representing a dense matrix
    :return: A tuple containing (values array, column indices array, row pointer array)
    """
    vals = []
    rows = []
    cols = []
    count = 0
    for i in range(len(dense_matrix)):
        rows.append(count)
        for j in range(len(dense_matrix[0])):
            if dense_matrix[i][j] != 0:
                vals.append(dense_matrix[i][j])
                cols.append(j)
                count += 1
    rows.append(count)
    return vals, cols, rows
