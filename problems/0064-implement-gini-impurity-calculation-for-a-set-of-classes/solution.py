
import numpy as np

def gini_impurity(y):
    """
    Calculate Gini Impurity for a list of class labels.

    :param y: List of class labels
    :return: Gini Impurity rounded to three decimal places
    """

    tmp = sorted(y)
    result = []
    count = 1
    for i in range(1,len(tmp)):
        if tmp[i-1] == tmp[i]:
            count += 1
        else:
            result.append(count)
            count = 1
    result.append(count)
    val = 1
    mysum = sum(result)
    for i in range(len(result)):
        val -= (result[i] / mysum) ** 2
    return round(val,3)