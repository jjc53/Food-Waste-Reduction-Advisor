from typing import Dict, Any

class Planner:
    """
    Planner agent: interprets user intent and decomposes into tasks.
    """
    def __init__(self):
        pass

    def plan(self, user_input: str, session: Dict[str, Any], memory: Dict[str, Any]) -> Dict[str, Any]:
        # Very simple rule-based planner for demo purposes
        intent = "recipe"
        if "store" in user_input.lower() or "storage" in user_input.lower():
            intent = "storage"
        elif "expire" in user_input.lower() or "expire" in user_input.lower() or "spoil" in user_input.lower():
            intent = "spoilage"
        elif "shopping" in user_input.lower() or "buy" in user_input.lower():
            intent = "shopping"
        return {
            "intent": intent,
            "tasks": [
                {"task": "parse_ingredients"},
                {"task": "generate_recipes" if intent=="recipe" else "provide_info"}
            ],
            "user_input": user_input
        }
