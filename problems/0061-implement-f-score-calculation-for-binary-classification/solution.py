import numpy as np

def f_score(y_true, y_pred, beta):
    """
    Calculate F-Score for a binary classification task.

    :param y_true: Numpy array of true labels
    :param y_pred: Numpy array of predicted labels
    :param beta: Weight of recall relative to precision (beta > 1 favours recall)
    :return: F-Score rounded to three decimal places
    """
    tp = 0
    fp = 0
    fn = 0

    for i in range(len(y_true)):
        if y_true[i] == 1:
            if y_pred[i] == 1:
                tp += 1
            elif y_pred[i] == 0:
                fn += 1
        elif y_pred[i] == 1:
            if y_true[i] == 0:
                fp += 1
    
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)

    denominator = beta ** 2 * precision + recall
    if denominator == 0:
        return 0.0
    else:
        return round((1 + beta ** 2) * precision * recall / denominator,3)
