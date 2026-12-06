
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    result = []
    numerator = 0
    denominator = 0
    for vi,Li in zip(v,L):
        numerator += vi * Li
        denominator += Li ** 2
    for Li in L:
        result.append(numerator / denominator * Li)


    return result
