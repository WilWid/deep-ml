
import numpy as np

def rmse(y_true, y_pred):
    if np.shape(y_true) != np.shape(y_pred) or len(y_true) == 0 or len(y_pred) == 0:
        raise ValueError
    rmse_res = np.sqrt(np.mean((y_pred-y_true) ** 2))
    return round(rmse_res,3)
