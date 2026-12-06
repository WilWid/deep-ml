def compressed_col_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix into its Compressed Column Sparse (CSC) representation.

    :param dense_matrix: List of lists representing the dense matrix
    :return: Tuple of (values, row indices, column pointer)
    """
    vals = []
    rows = []
    cols = []
    count = 0
    for j in range(len(dense_matrix[0])):
        cols.append(count)
        for i in range(len(dense_matrix)):
            if dense_matrix[i][j] != 0:
                vals.append(dense_matrix[i][j])
                rows.append(i)
                count += 1
    cols.append(count)
    return vals, rows, cols
