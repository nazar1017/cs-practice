"""Чтение матчей Премьер-лиги из открытого CSV."""

import csv
from datetime import date
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
SOURCE = PROJECT_DIR / "data" / "source.csv"
NUMBER_FIELDS = ("FTHG", "FTAG", "HS")
TEXT_FIELDS = ("HomeTeam", "AwayTeam", "FTR")


def load_matches(path=SOURCE):
    """Возвращает список словарей с датой, командами, счётом и ударами."""
    matches = []
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        required = {"Date", *NUMBER_FIELDS, *TEXT_FIELDS}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"В CSV нет столбцов: {', '.join(sorted(missing))}")

        for row in reader:
            try:
                match = {field: row[field].strip() for field in TEXT_FIELDS}
                if not match["HomeTeam"] or not match["AwayTeam"]:
                    raise ValueError("пустое название команды")
                if match["HomeTeam"] == match["AwayTeam"]:
                    raise ValueError("в матче указана одна команда")
                match["Date"] = date.fromisoformat(row["Date"].strip())
                for field in NUMBER_FIELDS:
                    value = int(row[field])
                    if value < 0:
                        raise ValueError(f"отрицательное значение в {field}")
                    match[field] = value
                home_goals, away_goals = match["FTHG"], match["FTAG"]
                result = "H" if home_goals > away_goals else "A" if home_goals < away_goals else "D"
                if match["FTR"] != result:
                    raise ValueError("исход матча расходится со счётом")
            except (AttributeError, TypeError, ValueError) as error:
                raise ValueError(f"Строка {reader.line_num}: {error}") from error
            matches.append(match)

    if not matches:
        raise ValueError("CSV не содержит матчей")
    return matches
