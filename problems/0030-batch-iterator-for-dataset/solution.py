import numpy as np

def batch_iterator(X, y=None, batch_size=64):
    
    result = []
    X = np.array(X)
    if y is None:
        for i in range(len(X) // batch_size + 1):
            xcurr = X[i*batch_size:i*batch_size+batch_size]
            result.append([xcurr.tolist()])
    else:
        y = np.array(y)
        for i in range(len(X) // batch_size + 1):
            xcurr = X[i*batch_size:i*batch_size+batch_size]
            ycurr = y[i*batch_size:i*batch_size+batch_size]
            result.append([xcurr.tolist(),ycurr.tolist()])
    return result
    