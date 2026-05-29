import numpy as np


def calculate_mean(data):
    return np.mean(data)


def calculate_median(data):
    return np.median(data)


def calculate_mode(data):
    values, counts = np.unique(data, return_counts=True)
    index = np.argmax(counts)

    return values[index]


def calculate_variance(data):
    return np.var(data)


def calculate_standard_deviation(data):
    return np.std(data)


def calculate_range(data):
    return np.max(data) - np.min(data)