
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """


    ls = sum(li ** 2 for li in L) ** 0.5
    vl = sum(vi * li for vi, li in zip(v, L))

    return [li * vl / ls / ls for li in L]
