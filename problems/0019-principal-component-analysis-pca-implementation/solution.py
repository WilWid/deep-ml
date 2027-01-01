import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    Xbar = np.mean(data,axis=0)
    Xstd = np.std(data,axis=0)

    X = (data - Xbar) / Xstd
    eigvecs = np.matmul(X.T, X)
    eigval, eigvec = np.linalg.eigh(eigvecs)
    for i in range(len(eigvec)):
        if abs(eigvec[0,i]) > 1e-10 and eigvec[0,i] < 0:
            eigvec[:,i] = - eigvec[:,i]
    eigvec = eigvec[:,-k:]
    return eigvec
    
