import numpy as np

def phi_transform(data: list[float], degree: int) -> list[list[float]]:
    """
    Perform a Phi Transformation to map input features into a higher-dimensional space by generating polynomial features.

    Args:
        data (list[float]): A list of numerical values to transform.
        degree (int): The degree of the polynomial expansion.

    """
    tmp = []
    result = []
    if degree >= 1:
        for i in range(len(data)):
            for j in range(degree+1):
                tmp.append(data[i]**j)
            result.append(tmp)
            tmp = []
        return result
    else:
        return []
            





