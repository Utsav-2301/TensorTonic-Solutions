import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    # if I just simply use the exponential to do this, then it won't work for very high values
    # because in that case, the integer/float limit would be overflowed and hence the code
    # would return an error
    # so what we need to do is that follow the theoretical process that is when the value is 
    # positive, then use the generic one, because then even a high positive would be high negative,
    # and the calculation would be easy, and when the value is highly negative, then use the other 
    # way, so that negative values remain negative only instead of being positive
    x_arr = np.asarray(x)
    ans = np.where(
        x_arr>=0,
        1/(1+np.exp(-x_arr)),
        np.exp(x_arr)/(1+np.exp(x_arr))
    )
    return ans
    pass