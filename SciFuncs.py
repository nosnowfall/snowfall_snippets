import numpy as np

def rms(sample: np.ndarray) -> float:
    """returns the root mean squared value of an entire sample. does not account for periodicity"""
    return np.sqrt(np.mean(sample**2))


def test():
    """dummy test for later"""
    return True

if __name__ == "__main__":
    try:
        test()
    except Exception as e:
        raise e
