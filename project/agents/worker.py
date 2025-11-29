from typing import Dict, Any, List
from project.tools.tools import IngredientParser, RecipeTool, SpoilageEstimator, StorageKB, ImpactCalculator

class Worker:
    """
    Worker agent: performs concrete tasks using tools.
    """
    def __init__(self):
        self.parser = IngredientParser()
        self.recipes = RecipeTool()
        self.spoilage = SpoilageEstimator()
        self.storage = StorageKB()
        self.impact = ImpactCalculator()

    def handle_tasks(self, plan: Dict[str, Any], session: Dict[str, Any], memory: Dict[str, Any]) -> Dict[str, Any]:
        user_input = plan.get("user_input","")
        parsed = self.parser.parse(user_input)
        result = {"parsed": parsed}
        intent = plan.get("intent","recipe")
        if intent == "recipe":
            recipes = self.recipes.find_recipes(parsed, memory)
            result["recipes"] = recipes
        elif intent == "storage":
            tips = self.storage.lookup(parsed)
            result["storage"] = tips
        elif intent == "spoilage":
            spoil = self.spoilage.estimate(parsed, memory)
            result["spoilage"] = spoil
        else:
            result["info"] = {"note":"No specialized worker for intent: "+intent}
        # Add impact estimate where applicable
        result["impact"] = self.impact.estimate(parsed)
        return result
