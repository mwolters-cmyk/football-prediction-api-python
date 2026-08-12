"""Print win probabilities for the next few fixtures.

    export PLAYERELO_API_KEY=your_key   # free key: https://playerelo.football/api-access
    python examples/predictions.py
"""

from playerelo import PlayerElo


def pct(x: float | None) -> str:
    return f"{round(100 * x)}%" if isinstance(x, (int, float)) else "  ?"


def main() -> None:
    pe = PlayerElo()
    for m in pe.predictions(limit=10):
        home = m.get("home_team", "?")
        away = m.get("away_team", "?")
        print(
            f"{home:>22}  vs  {away:<22}  "
            f"H {pct(m.get('prob_home'))}  D {pct(m.get('prob_draw'))}  A {pct(m.get('prob_away'))}"
        )


if __name__ == "__main__":
    main()
