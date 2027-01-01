import numpy as np
def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    
    def sigmoid(x):
        return 1 / (1 + np.exp(-x))

    def forwardpass(features, weights, bias):
        return sigmoid(np.matmul(weights,features.T) + bias)

    def mse(ypred,ytrue):
        return np.mean((ypred-ytrue)**2)
        
    def gradient(ytrue,weights,bias,features):
        ypred = forwardpass(features, weights, bias)
        grad = 2 * (ypred-ytrue) * ypred * (1 - ypred)
        tmp = np.zeros(np.shape(features))
        for i in range(len(grad)):
            tmp[i,:] = grad[i] * features[i,:]
        wgrad = np.mean(tmp,axis=0)
        bgrad = np.mean(grad,axis=0)
        return (wgrad,bgrad)
    
    loss = []
    weights = initial_weights
    bias = initial_bias
    # training loop
    for i in range(epochs):
        loss.append(mse(forwardpass(features,weights,bias),labels))
        wgrad, bgrad = gradient(labels,weights,bias,features)
        weights -= learning_rate * wgrad
        bias -= learning_rate * bgrad
    #loss.append(mse(forwardpass(features,weights,bias),labels))

    updated_weights = weights
    updated_bias = bias
    mse_values = loss
    return updated_weights, updated_bias, mse_values