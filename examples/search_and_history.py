"""Search a player by name, then print their recent Elo history.

    export PLAYERELO_API_KEY=your_key
    python examples/search_and_history.py "Pedri"
"""

import sys

from playerelo import PlayerElo


def main() -> None:
    query = sys.argv[1] if len(sys.argv) > 1 else "Pedri"
    pe = PlayerElo()

    matches = pe.search_players(query, limit=1)
    if not matches:
        print(f"No player found for {query!r}")
        return

    p = matches[0]
    print(f"{p['player_name']} — Elo {p.get('elo', '?'):.0f}\n")

    history = pe.player_history(p["player_id"])
    for row in history[-10:]:
        print(f"  {row.get('date', '?')}  Elo {row.get('elo_after', '?')}")


if __name__ == "__main__":
    main()
