import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    loss = 0
    regloss = alpha * np.transpose(w) @ w
    for i in range(len(X)):
        loss += (y[i] - np.transpose(X[i]) @ w) ** 2
    return 1 / len(X) * loss + regloss

