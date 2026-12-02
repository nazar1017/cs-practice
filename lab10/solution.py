import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    if not matrix:
        return []
    table = np.asarray(matrix, dtype=float)
    return table[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    if not matrix:
        return []
    table = np.asarray(matrix, dtype=float).copy()
    table[row_start:row_stop, column_start:column_stop] = value
    return table.tolist()


def matrix_vector_product(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    return (np.asarray(matrix, dtype=float) @ np.asarray(vector, dtype=float)).tolist()


def matrix_multiply(
    left: list[list[float]], right: list[list[float]]
) -> list[list[float]]:
    return (np.asarray(left, dtype=float) @ np.asarray(right, dtype=float)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    return np.asarray(matrix, dtype=float).T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    solution = np.linalg.solve(matrix, vector)
    return np.round(solution, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    return np.asarray(tensor, dtype=float).mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    difference = np.asarray(first, dtype=float) - np.asarray(second, dtype=float)
    return round(float(np.linalg.norm(difference)), 6)
