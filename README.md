# Football Prediction API — Python Client

A tiny, zero-dependency Python client for the **[PlayerElo football prediction & data API](https://playerelo.football/football-prediction-api)** — match predictions, player-level Elo ratings, rating history and derived analytics for **~77,000 players across 176 competitions**, updated daily.

Unlike team-level football APIs, PlayerElo rates **every individual player and coach** with an Elo system and predicts each fixture from the actual lineup. Get a **free API key** (500 requests/month, no credit card) at **[playerelo.football/api-access](https://playerelo.football/api-access)**.

## Install

```bash
pip install -e .          # from this repo
# or just copy the playerelo/ folder — it has no dependencies (stdlib only)
```

## Quick start

```python
from playerelo import PlayerElo

pe = PlayerElo(api_key="YOUR_KEY")   # or set PLAYERELO_API_KEY in the environment

# Upcoming match predictions
for m in pe.predictions(limit=5):
    print(m["home_team"], "vs", m["away_team"], "→", m.get("prob_home"))

# Top players by Elo
for p in pe.top_players(limit=10):
    print(p["player_name"], p["elo"])

# Search + history
pedri = pe.search_players("Pedri", limit=1)[0]
history = pe.player_history(pedri["player_id"])
```

```bash
export PLAYERELO_API_KEY=your_key
python examples/predictions.py
python examples/top_players.py
python examples/search_and_history.py "Pedri"
```

## What the API covers

| Area | Endpoints |
|------|-----------|
| **Predictions** | upcoming match win probabilities, per-fixture scoreline odds, value bets |
| **Players** | Elo ratings, form (EAR), rank, full match history, market-value estimates, playing style |
| **Coaches** | Elo ratings, history, tactical style |
| **Clubs & leagues** | Team Elo, squads, league tables, rest-of-season simulations |

Full endpoint reference, pricing and a free self-serve key: **[playerelo.football/api-access](https://playerelo.football/api-access)**.

## Why player-level

Most football data is team-level or subjective match ratings. PlayerElo assigns each player and coach an objective Elo that updates from results alone — so a team's strength is just its lineup, and transfers, rotation and injuries fall out of the model for free. The same engine drives a public, daily-updated [prediction](https://playerelo.football/predictions) and [value-bet track record](https://playerelo.football/betting) you can audit yourself.

## Links

- **API docs & pricing:** https://playerelo.football/api-access
- **Prediction API:** https://playerelo.football/football-prediction-api
- **Live site:** https://playerelo.football
- **MCP server** (for AI agents): https://github.com/mwolters-cmyk/playerelo-mcp

## License

MIT — see [LICENSE](LICENSE). Data © PlayerElo; API use is governed by the [plan terms](https://playerelo.football/api-access).
