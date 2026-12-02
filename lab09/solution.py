import numpy as np


def make_hours() -> list[int]:
    return np.arange(0, 24, 3).tolist()


def vector_report(values: list[float]) -> dict:
    vector = np.asarray(values, dtype=float)
    return {
        "third": float(vector[2]),
        "last": float(vector[-1]),
        "middle": vector[2:6].tolist(),
        "every_second": vector[::2].tolist(),
        "reversed": vector[::-1].tolist(),
    }


def change_vector(values: list[float]) -> list[float]:
    vector = np.asarray(values, dtype=float).copy()
    vector[2:5] = 99
    vector[::2] = -1
    return vector.tolist()


def cap_above(values: list[float], limit: float) -> list[float]:
    vector = np.asarray(values, dtype=float).copy()
    vector[vector > limit] = limit
    return vector.tolist()


def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    vector = np.asarray(values, dtype=float)
    return (vector * 9 / 5 + 32).tolist()
