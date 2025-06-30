import numpy as np

def rms(sample: np.ndarray) -> float:
    """returns the root mean squared value of an entire sample. does not account for periodicity"""
    return np.sqrt(np.mean(sample**2))

def parallel(a:float, b:float) -> float:
    """returns a||b for parallel combination of impedances, etc.
    broadcastable to 1 ndarray, not sure about 2"""
    return a*b / (a + b)

def test():
    """dummy test for later"""
    return True

if __name__ == "__main__":
    try:
        test()
    except Exception as e:
        raise e
