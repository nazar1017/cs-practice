"""Четыре графика Matplotlib из исходного файла матчей."""

from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MaxNLocator

from analysis import average, matches_by_month, team_averages
from load_data import PROJECT_DIR, load_matches


CHARTS = PROJECT_DIR / "charts"
HOME_COLOR = "#205575"
AWAY_COLOR = "#b65c36"


def save(fig, filename):
    CHARTS.mkdir(exist_ok=True)
    fig.savefig(CHARTS / filename, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_monthly(matches):
    months = matches_by_month(matches)
    labels = [datetime.strptime(month, "%Y-%m").strftime("%m.%Y") for month in months]
    fig, axis = plt.subplots(figsize=(10.5, 5))
    for field, name, color in (
        ("FTHG", "Хозяева", HOME_COLOR),
        ("FTAG", "Гости", AWAY_COLOR),
    ):
        means = [average([match[field] for match in rows]) for rows in months.values()]
        axis.plot(labels, means, marker="o", linewidth=2, label=name, color=color)
    axis.set(
        title="Голы хозяев и гостей по месяцам",
        xlabel="Месяц сезона АПЛ 2025/26",
        ylabel="Средние голы за матч",
        ylim=(0, None),
    )
    axis.grid(axis="y", alpha=0.25)
    axis.legend(frameon=False, loc="lower left")
    save(fig, "01_monthly_goals.png")


def draw_by_team(matches):
    ranking = team_averages(matches)
    positions = np.arange(len(ranking))
    fig, axis = plt.subplots(figsize=(9.4, 9.1))
    axis.barh(
        positions - 0.18, [row["home_average"] for row in ranking],
        height=0.34, label="Дома", color=HOME_COLOR,
    )
    axis.barh(
        positions + 0.18, [row["away_average"] for row in ranking],
        height=0.34, label="В гостях", color=AWAY_COLOR,
    )
    axis.set_yticks(positions, [row["team"] for row in ranking])
    axis.invert_yaxis()
    axis.set(
        title="Средние очки команд дома и в гостях",
        xlabel="Очки за матч",
        ylabel="Команды по убыванию домашнего преимущества",
        xlim=(0, None),
    )
    axis.set_axisbelow(True)
    axis.grid(axis="x", alpha=0.25)
    axis.legend(frameon=False, loc="lower right")
    save(fig, "02_points_by_team.png")


def draw_histogram(matches):
    goals = [match["FTHG"] for match in matches]
    fig, axis = plt.subplots(figsize=(8, 4.8))
    bins = np.arange(-0.5, max(goals) + 1.5, 1)
    axis.hist(goals, bins=bins, color=HOME_COLOR, edgecolor="white", rwidth=0.9)
    axis.set_xticks(range(max(goals) + 1))
    axis.set(
        title="Распределение голов хозяев",
        xlabel="Голы хозяев за матч",
        ylabel="Число матчей",
    )
    axis.set_axisbelow(True)
    axis.grid(axis="y", alpha=0.25)
    save(fig, "03_home_goals_histogram.png")


def draw_scatter(matches):
    shots = [match["HS"] for match in matches]
    goals = [match["FTHG"] for match in matches]
    fig, axis = plt.subplots(figsize=(8, 4.8))
    axis.scatter(shots, goals, s=48, alpha=0.28, color=HOME_COLOR, edgecolors="none")
    axis.set(
        title="Удары и голы хозяев",
        xlabel="Удары хозяев за матч",
        ylabel="Голы хозяев за матч",
    )
    axis.yaxis.set_major_locator(MaxNLocator(integer=True))
    axis.set_axisbelow(True)
    axis.grid(alpha=0.22)
    save(fig, "04_home_shots_vs_goals.png")


def main():
    matches = load_matches()
    draw_monthly(matches)
    draw_by_team(matches)
    draw_histogram(matches)
    draw_scatter(matches)


if __name__ == "__main__":
    main()
