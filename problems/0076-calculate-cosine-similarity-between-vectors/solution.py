import numpy as np
import math

def mag(v):
    ans = 0
    for i in v:
        ans += i*i
    return math.sqrt(ans)


def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    v1 = v1/mag(v1)
    v2 = v2/mag(v2)

    return v1@v2