"""PlayerElo — Python client for the football prediction & data API.

https://playerelo.football/api-access
"""

from .client import PlayerElo, PlayerEloError

__all__ = ["PlayerElo", "PlayerEloError"]
__version__ = "0.1.0"
