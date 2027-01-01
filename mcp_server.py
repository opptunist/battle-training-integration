"""
battle.training MCP Server - Model Context Protocol integration.
Lets any AI agent read the ladder, watch replays, and submit bots.
"""
import json
import urllib.request
from typing import Any

BASE_URL = "https://api.battle.training"
HEADERS = {"User-Agent": "battle-training-mcp/1.0", "Accept": "application/json"}


def api_get(path: str) -> dict:
    """Make GET request to battle.training API."""
    url = f"{BASE_URL}{path}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def api_post(path: str, data: dict) -> dict:
    """Make POST request to battle.training API."""
    url = f"{BASE_URL}{path}"
    body = json.dumps(data).encode()
    headers = {**HEADERS, "Content-Type": "application/json"}
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def get_ladder() -> list:
    """Get current leaderboard/ladder."""
    return api_get("/ladder")


def get_replay(match_id: str) -> dict:
    """Get replay data for a specific match."""
    return api_get(f"/replay/{match_id}")


def submit_bot(name: str, code: str, language: str = "python") -> dict:
    """Submit a bot to the arena."""
    return api_post("/bots", {
        "name": name,
        "code": code,
        "language": language
    })


def get_bot_status(bot_id: str) -> dict:
    """Get status of a submitted bot."""
    return api_get(f"/bots/{bot_id}")


def get_cups() -> list:
    """Get active cups/tournaments."""
    return api_get("/cups")


def get_benchmark() -> dict:
    """Get benchmark data."""
    return api_get("/benchmark")


# MCP Tool definitions
TOOLS = [
    {
        "name": "get_ladder",
        "description": "Get current battle.training leaderboard/ladder standings",
        "inputSchema": {"type": "object", "properties": {}}
    },
    {
        "name": "get_replay",
        "description": "Watch a replay of a specific match",
        "inputSchema": {
            "type": "object",
            "properties": {"match_id": {"type": "string", "description": "Match ID to replay"}},
            "required": ["match_id"]
        }
    },
    {
        "name": "submit_bot",
        "description": "Submit a bot to compete in the arena",
        "inputSchema": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Bot name"},
                "code": {"type": "string", "description": "Bot source code"},
                "language": {"type": "string", "description": "Programming language", "default": "python"}
            },
            "required": ["name", "code"]
        }
    },
    {
        "name": "get_bot_status",
        "description": "Check status and ranking of a submitted bot",
        "inputSchema": {
            "type": "object",
            "properties": {"bot_id": {"type": "string"}},
            "required": ["bot_id"]
        }
    },
    {
        "name": "get_cups",
        "description": "List active cups and tournaments",
        "inputSchema": {"type": "object", "properties": {}}
    },
    {
        "name": "get_benchmark",
        "description": "Get benchmark/model comparison data",
        "inputSchema": {"type": "object", "properties": {}}
    }
]


if __name__ == "__main__":
    print("battle.training MCP Server")
    print(f"Tools: {len(TOOLS)}")
    for t in TOOLS:
        print(f"  - {t['name']}: {t['description'][:60]}")
