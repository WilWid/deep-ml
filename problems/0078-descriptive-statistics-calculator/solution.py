import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    data = np.array(data)
    mydata = {}
    mydata["mean"] = np.mean(data)
    mydata["median"] = np.median(data)
    vals,counts = np.unique(data, return_counts=True)
    mode = int(vals[np.argmax(counts)])
    mydata["mode"] = mode
    mydata["variance"] = (np.std(data)) ** 2
    mydata["standard_deviation"] = np.std(data)
    mydata["25th_percentile"] = np.percentile(data,25)
    mydata["50th_percentile"] = np.percentile(data,50)
    mydata["75th_percentile"] = np.percentile(data,75)
    mydata["interquartile_range"] = mydata["75th_percentile"] - mydata["25th_percentile"]
    return mydata
