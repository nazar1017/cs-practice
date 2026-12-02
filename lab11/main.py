from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
VISITORS = [42, 55, 61, 58, 76, 33, 18]

COURSES = ["Python", "Английский", "Дизайн", "Робототехника"]
STUDENTS = [34, 21, 17, 28]

TRAVEL_MINUTES = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

STUDY_HOURS = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
TEST_SCORE = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]


def draw_library(ax):
    ax.plot(DAYS, VISITORS, marker="o", color="#28548a", linewidth=2)
    ax.set(
        title="Посещения библиотеки за неделю",
        xlabel="День недели",
        ylabel="Посещения, чел.",
    )
    ax.set_axisbelow(True)
    ax.grid(alpha=0.25)


def draw_courses(ax):
    bars = ax.bar(COURSES, STUDENTS, color="#208576")
    ax.bar_label(bars, padding=3)
    ax.set(
        title="Запись на факультативы",
        xlabel="Факультатив",
        ylabel="Студенты, чел.",
        ylim=(0, 40),
    )
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.25)


def draw_travel_time(ax):
    ax.hist(TRAVEL_MINUTES, bins=6, color="#28548a", edgecolor="white")
    ax.set(
        title="Время на дорогу до университета",
        xlabel="Время, мин",
        ylabel="Число студентов",
    )
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.25)


def draw_study_score(ax):
    ax.scatter(STUDY_HOURS, TEST_SCORE, s=70, alpha=0.7, color="#208576")
    ax.set(
        title="Подготовка и результат теста",
        xlabel="Подготовка, часы",
        ylabel="Баллы",
    )


def save_figure(fig, destination):
    fig.savefig(destination, dpi=150)
    plt.close(fig)


def main():
    charts = Path(__file__).resolve().parent / "charts"
    charts.mkdir(exist_ok=True)

    plots = (
        (draw_library, "01_library.png"),
        (draw_courses, "02_courses.png"),
        (draw_travel_time, "03_travel_time.png"),
        (draw_study_score, "04_study_score.png"),
    )
    for draw, filename in plots:
        fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
        draw(ax)
        save_figure(fig, charts / filename)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4), layout="constrained")
    draw_library(axes[0])
    draw_courses(axes[1])
    fig.suptitle("Данные студенческого кампуса")
    save_figure(fig, charts / "05_two_panels.png")


if __name__ == "__main__":
    main()
