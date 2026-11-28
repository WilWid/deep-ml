import numpy as np

def make_diagonal(x):
    matrix = np.zeros((len(x),len(x)))
    for i in range(len(x)):
        matrix[i,i] = x[i]
    return matrix