"""Print the current top 20 players by Elo rating.

    export PLAYERELO_API_KEY=your_key
    python examples/top_players.py
"""

from playerelo import PlayerElo


def main() -> None:
    pe = PlayerElo()
    for i, p in enumerate(pe.top_players(limit=20), start=1):
        name = p.get("player_name", "?")
        elo = p.get("elo")
        team = p.get("current_team", "")
        elo_str = f"{elo:.0f}" if isinstance(elo, (int, float)) else "?"
        print(f"{i:>2}. {name:<26} {elo_str:>5}  {team}")


if __name__ == "__main__":
    main()
