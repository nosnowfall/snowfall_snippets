import numpy as np

def rms(sample: np.ndarray, ac:bool=True) -> float:
    """
    Returns the (AC) RMS of sample.

    Parameters
    -----------
        sample : array like
            sample
        ac : bool, default True
            computes AC rms if True, DC if false
    """
    if ac:
        m = np.mean(sample)
        return np.sqrt(np.mean((sample - m)**2))
    else:
        return np.sqrt(np.mean(sample**2))

def parallel(a:float, b:float) -> float:
    """returns a||b for parallel combination of impedances, etc.
    broadcastable to 1 ndarray, not sure about 2
    """
    return a*b / (a + b)