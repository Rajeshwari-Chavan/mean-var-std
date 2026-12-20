import numpy as np


def calculate(data):
    if len(data) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(data).reshape(3, 3)

    metrics = {
        "mean": np.mean,
        "variance": np.var,
        "standard deviation": np.std,
        "max": np.max,
        "min": np.min,
        "sum": np.sum,
    }

    return {
        name: [
            func(matrix, axis=0).tolist(),
            func(matrix, axis=1).tolist(),
            func(matrix).item(),
        ]
        for name, func in metrics.items()
    }
