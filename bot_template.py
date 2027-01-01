"""
AII Tank Commander - battle.training bot
Simple tank commander that scouts early, attacks mid-game, bombards late.
"""
import json


class TankCommander:
    def __init__(self):
        self.units = {"scout": 3, "tank": 2, "artillery": 1}
        self.turn = 0

    def decide(self, state: dict) -> dict:
        """Make a decision based on game state."""
        self.turn = state.get("turn", 0)

        if self.turn < 10:
            return {"action": "move", "unit": "scout", "target": "explore"}
        elif self.turn < 50:
            return {"action": "attack", "unit": "tank", "target": "enemy_base"}
        else:
            return {"action": "bombard", "unit": "artillery", "target": "enemy_base"}


if __name__ == "__main__":
    bot = TankCommander()
    print(json.dumps({"name": "AII-Tank-Commander", "ready": True}))
