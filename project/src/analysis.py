"""Шесть расчётов по матчам средствами стандартного Python."""

from load_data import PROJECT_DIR, load_matches


ANSWERS = PROJECT_DIR / "results" / "answers.txt"
POINTS = {"H": (3, 0), "D": (1, 1), "A": (0, 3)}


def average(values):
    return sum(values) / len(values)


def goal_total(match):
    """Общее число голов в матче, рассчитанное по двум столбцам CSV."""
    return match["FTHG"] + match["FTAG"]


def results_by_outcome(matches):
    counts = dict.fromkeys(POINTS, 0)
    for match in matches:
        counts[match["FTR"]] += 1
    return counts


def matches_by_month(matches):
    months = {}
    for match in matches:
        month = match["Date"].strftime("%Y-%m")
        months.setdefault(month, []).append(match)
    return dict(sorted(months.items()))


def team_averages(matches):
    """Считает средние очки команды раздельно для двух мест проведения."""
    teams = {}
    for match in matches:
        home, away = match["HomeTeam"], match["AwayTeam"]
        home_points, away_points = POINTS[match["FTR"]]
        teams.setdefault(home, {"home": [], "away": []})["home"].append(home_points)
        teams.setdefault(away, {"home": [], "away": []})["away"].append(away_points)

    ranking = []
    for name, points in teams.items():
        if not points["home"] or not points["away"]:
            continue
        home_average = average(points["home"])
        away_average = average(points["away"])
        ranking.append({
            "team": name,
            "home_matches": len(points["home"]),
            "away_matches": len(points["away"]),
            "home_points": sum(points["home"]),
            "away_points": sum(points["away"]),
            "home_average": home_average,
            "away_average": away_average,
            "difference": home_average - away_average,
        })
    return sorted(ranking, key=lambda row: (-round(row["difference"], 12), row["team"]))


def render_answers(matches):
    count = len(matches)
    home_goals = [match["FTHG"] for match in matches]
    away_goals = [match["FTAG"] for match in matches]
    ranking = team_averages(matches)
    leader = ranking[0]
    outcomes = results_by_outcome(matches)

    lines = [
        "Домашнее преимущество в АПЛ 2025/26",
        "",
        f"1. Строк с матчами прочитано: {count}.",
        f"2. Голы хозяев: всего {sum(home_goals)}, в среднем {average(home_goals):.2f} за матч.",
        f"3. Наибольшая разница в очках за матч дома и в гостях: {leader['team']}.",
        f"   Дома {leader['home_average']:.2f}, в гостях {leader['away_average']:.2f}, "
        f"разница {leader['difference']:+.2f}.",
        "4. Результативность по месяцам (средние голы за матч):",
        "   Месяц    Матчи    Хозяева    Гости",
    ]
    for month, rows in matches_by_month(matches).items():
        home_mean = average([row["FTHG"] for row in rows])
        away_mean = average([row["FTAG"] for row in rows])
        lines.append(f"   {month}  {len(rows):>5}      {home_mean:.2f}      {away_mean:.2f}")

    lines.extend([
        "5. Сравнение двух групп: хозяева и гости.",
        f"   Хозяева: {sum(home_goals)} голов, {average(home_goals):.2f} за матч.",
        f"   Гости: {sum(away_goals)} голов, {average(away_goals):.2f} за матч.",
        f"   Победы хозяев: {outcomes['H']} ({outcomes['H'] / count:.1%}).",
        f"   Ничьи: {outcomes['D']} ({outcomes['D'] / count:.1%}).",
        f"   Победы гостей: {outcomes['A']} ({outcomes['A'] / count:.1%}).",
        "6. Производный показатель: голы за матч = голы хозяев + голы гостей.",
        f"   Среднее по всем матчам: {average([goal_total(row) for row in matches]):.2f}.",
        "",
        "Команды по разнице средних очков дома и в гостях:",
        f"   {'Команда':<18} {'Дома':>6} {'Гости':>6} {'Разница':>8}",
    ])
    for row in ranking:
        lines.append(
            f"   {row['team']:<18} {row['home_average']:>6.2f} "
            f"{row['away_average']:>6.2f} {row['difference']:>+8.2f}"
        )
    return "\n".join(lines)


def main():
    answers = render_answers(load_matches())
    print(answers)
    ANSWERS.parent.mkdir(exist_ok=True)
    ANSWERS.write_text(answers + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
