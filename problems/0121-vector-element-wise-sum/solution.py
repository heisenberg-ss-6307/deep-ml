import numpy as np
def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    if len(a)!=len(b):
        return -1
    else:
        v1 = np.array(a)
        v2 = np.array(b)
        v3 = v1+v2
        return v3
    pass