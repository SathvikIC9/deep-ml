import numpy as np

def cosine_similarity(v1, v2):
    c=0
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    for i in range(len(v1)):
        c = np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2))

    return c

    pass