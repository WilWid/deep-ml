
import numpy as np

def jaccard_index(y_true, y_pred):
    intersection = 0
    A = sum(y_pred)
    B = sum(y_true)
    for i in range(len(y_true)):
        if y_pred[i] == 1 and y_true[i] == 1:
            intersection += 1
    if intersection == 0:
        return 0.0
    else:
        result = intersection / (A + B - intersection)
    return round(result, 3)
