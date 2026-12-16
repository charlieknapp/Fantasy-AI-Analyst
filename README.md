# Fantasy AI Analyst

> An AI assistant for my ESPN fantasy football league. Ask it about league history (trades, waivers, drafts, matchups) or get stat-backed start/sit, waiver and trade advice. Built with Claude tool use, DuckDB, MCP and evals, and used by real leaguemates through Discord.

<!-- Demo GIF here (M7): a history question, then a start/sit question with cited stats -->

## Why I built this
<!-- 2 to 3 sentences: practicing forward-deployed engineering with a real "customer" (my league). Messy unofficial API, real users, measurable accuracy. -->

## What you can ask it
**League history**
<!-- 3 example questions and short real answers, e.g. "Who won the Week 6 trade between X and Y?", "Which draft pick returned the most points?", "Who has made the most waiver moves?" -->

**Advice backed by stats**
<!-- 2 to 3 examples, e.g. "Should I start A or B this week?" with the cited numbers: recent points, usage, snap share, opponent rank, projection -->

## Architecture
<!-- Diagram: ESPN API + nflverse -> sources/ -> DuckDB -> stats/ + advice/ -> agent tools -> CLI / Discord bot / MCP server. GitHub Actions refreshes data on a schedule. -->

- **Sources:** <!-- ESPN auth via espn_s2/SWID cookies; source isolation so Sleeper can be added as one module -->
- **Database:** <!-- DuckDB schema, refresh command, refresh schedule -->
- **Player ID matching:** <!-- how ESPN IDs were matched to nflverse IDs, match rate, how misses are handled -->
- **Stats and advice:** <!-- which signals drive start/sit; how "no lookahead" is enforced -->
- **Agent:** <!-- tool list; why the model picks tools but code computes numbers; how answers cite evidence -->
- **Front ends:** <!-- one agent core behind CLI, Discord bot and MCP server -->

## Evals
### History questions
<!-- How the question set was built (answers computed from SQL), categories, scoring -->

| Version | Change | Accuracy | Avg cost / question | Avg latency |
|---|---|---|---|---|
| v1 | baseline | | | |
| v2 | | | | |

### Start/sit backtest
<!-- Replayed weeks X to Y of the 20XX season using only data available before each week -->

| Strategy | Hit rate (pick outscored the benched player) | Decisions |
|---|---|---|
| Higher ESPN projection | | |
| Assistant v1 | | |
| Assistant v2 | | |

<!-- 2 to 3 sentences on what moved the numbers and what still fails -->

## Real users
<!-- Leaguemates using it, questions asked, most common question types, feedback, the feature shipped because they asked -->

## Run it yourself
1. Install [uv](https://docs.astral.sh/uv/).
2. `git clone ... && cd fantasy-ai-analyst && uv sync`
3. Copy `.env.example` to `.env` and fill in `LEAGUE_ID`, `ESPN_S2` and `SWID` (private leagues only), `ANTHROPIC_API_KEY`, and `DISCORD_TOKEN` if running the bot.
   <!-- one line on how to find espn_s2 and SWID in browser dev tools -->
4. `uv run python -m ff_analyst.db.refresh`
5. `uv run python -m ff_analyst.agent`

<!-- MCP setup: Claude Desktop config snippet. Discord bot setup. -->

## Tech stack
Python, uv, DuckDB, espn_api, nflreadpy, Anthropic API (tool use), MCP Python SDK, discord.py, GitHub Actions, pytest, ruff.

## What I learned
<!-- 3 to 5 honest bullets: hardest integration problem, an eval or backtest surprise, a cost/latency tradeoff, what users actually asked for -->

## Roadmap
<!-- Sleeper support, draft-prep mode for 2027, web UI -->
