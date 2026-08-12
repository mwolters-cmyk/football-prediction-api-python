"""A tiny Python client for the PlayerElo football prediction & data API.

The API serves player-level Elo ratings, match predictions, history and derived
analytics for ~77k players across 176 competitions. Docs + free key:
https://playerelo.football/api-access

Auth is a Bearer token. Get a free key (500 requests/month, no card) at
https://playerelo.football/api-access and set it as PLAYERELO_API_KEY.
"""

from __future__ import annotations

import os
from typing import Any
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError

DEFAULT_BASE = "https://data-api.playerelo.football"


class PlayerEloError(RuntimeError):
    """Raised on a non-2xx API response (includes status + body)."""


class PlayerElo:
    """Thin wrapper over the PlayerElo REST API — one method per endpoint.

    >>> pe = PlayerElo()                    # reads PLAYERELO_API_KEY from env
    >>> for m in pe.predictions(limit=5):
    ...     print(m["home_team"], "vs", m["away_team"])
    """

    def __init__(self, api_key: str | None = None, base_url: str | None = None):
        self.api_key = api_key or os.environ.get("PLAYERELO_API_KEY", "")
        if not self.api_key:
            raise ValueError(
                "No API key. Get a free one at "
                "https://playerelo.football/api-access and pass it as "
                "PlayerElo(api_key=...) or set PLAYERELO_API_KEY."
            )
        self.base_url = (base_url or os.environ.get("PLAYERELO_BASE_URL", DEFAULT_BASE)).rstrip("/")

    # ── low-level ────────────────────────────────────────────────────────
    def _get(self, path: str, **params: Any) -> Any:
        query = {k: v for k, v in params.items() if v is not None}
        url = f"{self.base_url}{path}"
        if query:
            url = f"{url}?{urlencode(query)}"
        req = Request(url, headers={"Authorization": f"Bearer {self.api_key}"})
        try:
            with urlopen(req, timeout=30) as resp:
                import json

                return json.loads(resp.read().decode("utf-8"))
        except HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            raise PlayerEloError(f"{e.code} {e.reason} for {path}: {body}") from None

    # ── players ──────────────────────────────────────────────────────────
    def top_players(self, limit: int = 25, offset: int = 0) -> list[dict]:
        """Players ranked by Elo."""
        return self._get("/v1/players", limit=limit, offset=offset)

    def search_players(self, name: str, limit: int = 10) -> list[dict]:
        """Find players by (partial) name."""
        return self._get("/v1/players", search=name, limit=limit)

    def player(self, player_id: str | int) -> dict:
        """A single player (Elo, EAR, rank)."""
        return self._get(f"/v1/players/{player_id}")

    def player_history(self, player_id: str | int) -> list[dict]:
        """Match-by-match Elo & EAR history for a player."""
        return self._get(f"/v1/players/{player_id}/history")

    # ── coaches ──────────────────────────────────────────────────────────
    def top_coaches(self, limit: int = 25, offset: int = 0) -> list[dict]:
        return self._get("/v1/coaches", limit=limit, offset=offset)

    def coach(self, coach_id: str) -> dict:
        """A single coach. Coach ids look like ``coach_4``."""
        return self._get(f"/v1/coaches/{coach_id}")

    # ── predictions ──────────────────────────────────────────────────────
    def predictions(self, limit: int = 25) -> list[dict]:
        """Upcoming match predictions (home/draw/away probabilities)."""
        return self._get("/v1/predictions", limit=limit)

    def fixture_prediction(self, fixture_id: str | int) -> dict:
        """A single fixture: win probabilities + scoreline odds."""
        return self._get(f"/v1/fixtures/{fixture_id}/prediction")

    def value_bets(self, limit: int = 25) -> list[dict]:
        """Value-bet signals — our fair odds vs the market price."""
        return self._get("/v1/value-bets", limit=limit)

    # ── clubs & leagues ──────────────────────────────────────────────────
    def top_clubs(self, limit: int = 25) -> list[dict]:
        return self._get("/v1/clubs", limit=limit)

    def league_ranking(self, league_id: str | int) -> Any:
        return self._get(f"/v1/leagues/{league_id}/ranking")

    # ── account ──────────────────────────────────────────────────────────
    def usage(self) -> dict:
        """Your own request usage — does not count against quota."""
        return self._get("/v1/usage")
