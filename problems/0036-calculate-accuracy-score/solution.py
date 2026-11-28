import numpy as np

def accuracy_score(y_true, y_pred):
    numerator = 0
    for i in range(len(y_true)):
        if y_true[i] == y_pred[i]:
            numerator += 1
    
    return numerator / len(y_pred)