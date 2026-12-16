"""M0 smoke test: print the league name and current standings.

Usage:
    uv run python scripts/print_standings.py            # current season
    uv run python scripts/print_standings.py --year 2025

This is a throwaway check that our credentials and the ESPN API work.
In M1 this logic moves into src/ff_analyst/sources/espn.py.
"""

import argparse
import os
import sys
from datetime import date

from dotenv import load_dotenv
from espn_api.football import League


def current_season(today: date) -> int:
    """Return the NFL season year for a date.

    A season runs September to early February, so January to March still
    belong to the previous year's season.
    """
    return today.year if today.month >= 4 else today.year - 1


def load_league(year: int) -> League:
    """Read credentials from .env and return a fetched espn_api League."""
    load_dotenv()
    league_id = os.getenv("LEAGUE_ID")
    espn_s2 = os.getenv("ESPN_S2")
    swid = os.getenv("SWID")

    missing = [name for name, value in
               [("LEAGUE_ID", league_id), ("ESPN_S2", espn_s2), ("SWID", swid)]
               if not value]
    if missing:
        sys.exit(f"Missing in .env: {', '.join(missing)}")

    return League(league_id=int(league_id), year=year, espn_s2=espn_s2, swid=swid)


def main() -> None:
    parser = argparse.ArgumentParser(description="Print league name and standings.")
    parser.add_argument("--year", type=int, default=current_season(date.today()))
    args = parser.parse_args()

    league = load_league(args.year)

    print(f"{league.settings.name} ({args.year} season)\n")
    print(f"{'#':>2}  {'Team':<28} {'W-L-T':>7} {'PF':>8} {'PA':>8}")
    for rank, team in enumerate(league.standings(), start=1):
        record = f"{team.wins}-{team.losses}-{team.ties}"
        print(f"{rank:>2}  {team.team_name:<28} {record:>7} "
              f"{team.points_for:>8.1f} {team.points_against:>8.1f}")


if __name__ == "__main__":
    main()
