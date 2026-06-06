import numpy as np


def persistence_forecast(series, horizon: int = 1):
    last = series[-1]
    return np.repeat(last, horizon)
