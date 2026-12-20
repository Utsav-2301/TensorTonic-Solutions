import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    # we need to first allocate the same amount of space
    # we need to get the dimensions to create an ndarray of such size
    mat = np.asarray(A)
    h, w = mat.shape
    print(h, w)
    ans = np.zeros((w, h))
    print(ans)
    for i, vector in enumerate(mat):
        row_idx = i
        for j, val in enumerate(vector):
            col_idx = j
            print(row_idx, col_idx)
            ans[col_idx][row_idx] = val
            print(val)
            
        print(vector)
    print(ans)
    return ans
    pass
