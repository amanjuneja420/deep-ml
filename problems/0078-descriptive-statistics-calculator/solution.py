import numpy as np
from collections import defaultdict
import math

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    dct = {}
    sum = 0.0
    cnt = 0.0
    for i in range(len(data)):
        sum += data[i]
        cnt += 1.0
    mean = sum/cnt
    dct['mean'] = mean
    arr = np.sort(data)
    if len(arr)%2==0:
        dct['median'] = 1.0*(arr[len(arr)//2] + arr[len(arr)//2 -1])/2.0
    else:
        dct['median'] = 1.0*(arr[len(arr)//2])

    freq = defaultdict(int)
    for i in data:
        freq[i] += 1
    max_freq = 1
    mode = min(data)
    for k in freq:
        if max_freq < freq[k]:
            max_freq = freq[k]
            mode = k
    
    dct['mode'] = mode


    dct['variance'] = np.var(data)
    dct['standard_deviation'] = math.sqrt(dct['variance'])
    dct['25th_percentile'] = np.percentile(data,25)
    dct['50th_percentile'] = np.percentile(data,50)
    dct['75th_percentile'] = np.percentile(data,75)
    dct['interquartile_range'] = dct['75th_percentile'] - dct['25th_percentile']

    return dct