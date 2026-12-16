# CLAUDE.md

Context for Claude Code. Read this at the start of every session.

## What this project is
A personal AI assistant for teams in my real ESPN fantasy football league. Leaguemates can ask it:
- **League history:** transactions, trades, draft picks, matchups, standings and anything else that happened this season (and past seasons where available).
- **Advice:** start/sit decisions, waiver pickups and trade ideas, always backed by stats the assistant can cite.

It pulls ESPN league data and NFL stats into DuckDB, exposes them to a Claude agent through tools, and serves that agent from a CLI, a Discord bot and an MCP server.

The point of the project is to practice forward-deployed engineering skills: integrating a messy unofficial API, SQL, agents with tool use, evals, MCP and deploying to real users. Favor clear, explainable code over clever code, because I need to talk through every part in interviews.

## Current milestone
**M1: Data pipeline.** Done when one command rebuilds DuckDB with ESPN + nflverse data and 10 league questions are answerable in plain SQL.
(Update this line whenever a milestone is finished.)

## Stack
- Python 3.12+, managed with `uv` (`uv add <pkg>`, `uv run <cmd>`). Do not use pip directly.
- ESPN data: `espn_api` (unofficial ESPN Fantasy API).
- NFL stats: `nflreadpy` (nflverse data: weekly stats, snap counts, injuries, schedules).
- Database: DuckDB, single file at `data/league.duckdb` (gitignored).
- LLM: Anthropic Python SDK (Claude API with tool use).
- Interfaces: CLI, `discord.py` bot, official `mcp` Python SDK.
- Scheduling: GitHub Actions for data refresh.
- Tests: `pytest`. Lint and format: `ruff`.

## Layout
```
src/ff_analyst/
  sources/        # one module per data source; each returns our own clean models
    espn.py
    nflverse.py
  db/             # schema.sql, load functions, refresh entry point
  stats/          # history queries and player/matchup stats (usage, trends, opponent strength)
  advice/         # start/sit, waiver and trade evaluation logic built on stats/
  agent/          # tool definitions, system prompt, agent loop, CLI
  bot/            # Discord bot wrapping the agent
  mcp_server/     # MCP server wrapping the same tools
evals/            # history question set, start/sit backtest, runner, results/
tests/
scripts/          # one-off utilities
```

## Conventions
- **Source isolation:** only `sources/` knows about ESPN or nflverse formats. Everything else uses our own models. Adding Sleeper later should mean adding one module, nothing else.
- **The model chooses tools; code computes numbers.** Agent tools call `stats/` and `advice/` functions, never raw SQL written by the model.
- **Advice must cite its evidence.** Advice tools return the numbers behind a recommendation (recent points, targets/carries, snap share, opponent rank, ESPN projection), and the system prompt requires the answer to cite them. No advice without data.
- **No lookahead.** Any function used for advice takes a `season` and `week` and only uses data available before that week. This is what makes backtesting honest.
- One agent core, many front ends: CLI, Discord and MCP all call the same agent and tools.
- Type hints on public functions. Small functions with docstrings that say what they return.
- SQL lives in `.sql` files or clearly named constants. Use parameters, never string formatting, for values.
- Every stat and advice function gets at least one test with a hand-checked expected value.
- Before changing prompts or tools, run the evals and record before/after results in `evals/results/`.

## Secrets (important: this repo is public)
- `ESPN_S2`, `SWID`, `LEAGUE_ID`, `ANTHROPIC_API_KEY`, `DISCORD_TOKEN` live in `.env` and are read with `python-dotenv`. In GitHub Actions they are repository secrets.
- `.env` and `data/` must be in `.gitignore`. Never print, log, commit or hardcode these values. Keep `.env.example` with blank values up to date.

## Commands
- `uv run python -m ff_analyst.db.refresh` : rebuild the database
- `uv run python -m ff_analyst.agent` : chat with the assistant in the terminal
- `uv run python -m evals.run` : run history evals and the start/sit backtest
- `uv run pytest` / `uv run ruff check .`

## Milestones
- [x] **M0 Setup:** repo, uv, .env, CLAUDE.md; a script prints league name and standings
- [ ] **M1 Data pipeline:** ESPN teams, rosters, matchups, transactions, draft (all available seasons) + nflverse weekly stats, snaps, injuries, schedule; ESPN to nflverse player ID matching; one-command DuckDB refresh; 10 league questions answerable in plain SQL
- [ ] **M2 History assistant:** agent with tools for transactions, trades, draft picks, matchups, standings and team/player lookups; CLI chat answers multi-step questions like "who did best from trades this year?"
- [ ] **M3 Advice tools:** stat functions (recent form, usage, opponent strength, projections) and start/sit, waiver and trade tools that return cited evidence; no lookahead
- [ ] **M4 Evals:** 30+ history questions with SQL-computed answers (accuracy, cost, latency); start/sit backtest over past weeks measuring how often the pick outscored the benched player, compared with "start the higher ESPN projection"; before/after numbers
- [ ] **M5 MCP server:** works in Claude Desktop on someone else's machine
- [ ] **M6 Ship to the league:** Discord bot hosted (Render/Railway/Fly), scheduled data refresh in GitHub Actions; log usage; ship one feature leaguemates ask for
- [ ] **M7 Write-up:** README with diagram, eval and backtest results, demo GIF, real-usage numbers, lessons; two resume bullets

## How I want to work with Claude
- I'm learning. Explain the why behind non-obvious choices in a sentence or two, and let me write some pieces myself when I ask.
- Propose a short plan before large changes. Keep commits small with clear messages.
- Don't add dependencies without saying why.
