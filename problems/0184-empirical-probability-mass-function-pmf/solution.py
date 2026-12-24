from collections import defaultdict

def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    freq = defaultdict(int)
    for i in samples:
        freq[i] += 1
    
    lst = []
    for i in freq:
        freq[i] = freq[i]/len(samples)
        lst.append((i,freq[i]))
    
    return lst
    
    