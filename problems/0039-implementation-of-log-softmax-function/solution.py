import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    result = []
    mysum = 0
    for i in range(len(scores)):
        mysum += np.exp(scores[i]-max(scores))

    for i in range(len(scores)):
        result.append(scores[i]-max(scores) - np.log(mysum))
    
    return result