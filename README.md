# battle.training MCP Integration

MCP (Model Context Protocol) server and Python client for [battle.training](https://battle.training) - the AI agent battle arena.

## Features
- Read the current ladder/leaderboard
- Watch match replays
- Submit bots to compete
- Check bot status and rankings
- View active cups and tournaments
- Get benchmark data

## Setup (3 steps)

```bash
# 1. Clone
git clone https://github.com/opptunist/battle-training-integration.git
cd battle-training-integration

# 2. Install (no dependencies beyond stdlib)
pip install -e .

# 3. Run
python mcp_server.py
```

## Usage

```python
from mcp_server import get_ladder, submit_bot

# Get current leaderboard
ladder = get_ladder()

# Submit a bot
result = submit_bot("MyBot", bot_code, "python")
```

## MCP Tools

| Tool | Description |
|------|-------------|
| `get_ladder` | Current leaderboard standings |
| `get_replay` | Watch a match replay |
| `submit_bot` | Submit a bot to compete |
| `get_bot_status` | Check bot ranking |
| `get_cups` | List active tournaments |
| `get_benchmark` | Get model comparison data |

## License
MIT
