import numpy as np

def to_categorical(x, n_col=None):
    if n_col is None:
        n_col = max(x) + 1
    
    result = []
    for i in range(len(x)):
        tmp = []
        for j in range(n_col):
            if x[i] == j:
                tmp.append(1)
            else:
                tmp.append(0)
        result.append(tmp)

    return np.array(result)