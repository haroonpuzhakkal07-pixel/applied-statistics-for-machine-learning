import scipy.stats as stats
import numpy as np


def confidence_interval(data, confidence=0.95):

    mean = np.mean(data)


    error = stats.sem(data)


    interval = stats.t.interval(
        confidence,
        len(data)-1,
        loc=mean,
        scale=error
    )


    return interval