
import numpy as np

def r_squared(y_true, y_pred):
    ssr = sum((y_true - y_pred) ** 2)
    mean = 1 / len(y_true) * sum(y_true)
    sst = sum((y_true - mean) ** 2)
    return 1 - ssr / sst
