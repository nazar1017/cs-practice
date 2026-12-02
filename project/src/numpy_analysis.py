"""Массив, логическая маска и двумерный срез по тому же CSV."""

import numpy as np

from load_data import load_matches


def make_arrays(matches):
    values = np.array([match["FTHG"] for match in matches], dtype=int)
    table = np.array(
        [[match["FTHG"], match["FTAG"]] for match in matches],
        dtype=int,
    )
    return values, table


def main():
    values, table = make_arrays(load_matches())
    mean = values.mean()
    above_average = values[values > mean]

    print("Голы хозяев")
    print("Форма массива:", values.shape)
    print(f"Среднее: {mean:.4f}")
    print("Максимум:", values.max())
    print("Матчей, где голы хозяев выше среднего:", len(above_average))
    print("\nТаблица голов хозяев и гостей")
    print("Форма таблицы:", table.shape)
    print("Первые три строки и два столбца:")
    print(table[:3, :2])


if __name__ == "__main__":
    main()
