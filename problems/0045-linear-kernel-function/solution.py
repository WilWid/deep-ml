import numpy as np

def kernel_function(x1, x2):
    return np.transpose(x1) @ x2
