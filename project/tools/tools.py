from typing import Dict, Any, List
import datetime

class IngredientParser:
    def parse(self, text: str) -> List[Dict[str,Any]]:
        # Extremely simple parser: split by commas and newlines
        items = []
        parts = [p.strip() for p in text.replace("\\n",",").split(",") if p.strip()]
        for p in parts:
            items.append({"name": p, "quantity": None, "notes": ""})
        return items

class RecipeTool:
    SAMPLE_RECIPES = [
        {"title":"Tomato Bread Stir-fry","ingredients":["tomato","bread"], "uses":["tomato","bread"]},
        {"title":"Mixed Veg Curry","ingredients":["potato","carrot"], "uses":["potato","carrot"]},
        {"title":"Coriander Chutney","ingredients":["coriander","chilli"], "uses":["coriander","chilli"]},
    ]
    def find_recipes(self, parsed: List[Dict[str,Any]], memory: Dict[str,Any]) -> List[Dict[str,Any]]:
        names = [p["name"].lower() for p in parsed]
        results = []
        for r in self.SAMPLE_RECIPES:
            uses = [i for i in r["uses"] if i in names]
            if uses:
                results.append({"title": r["title"], "uses": uses})
        # fallback: return top samples
        if not results:
            return self.SAMPLE_RECIPES
        return results

class SpoilageEstimator:
    DEFAULT_SHELF = {
        "tomato":5, "bread":3, "coriander":4, "potato":30, "milk":7
    }
    def estimate(self, parsed: List[Dict[str,Any]], memory: Dict[str,Any]) -> Dict[str,Any]:
        out = {}
        for p in parsed:
            name = p["name"].lower()
            days = self.DEFAULT_SHELF.get(name,7)
            out[name] = {"days_left": days, "confidence": 0.6}
        return out

class StorageKB:
    KB = {
        "tomato":["Store at room temperature away from direct sunlight.","Refrigerate if cut."],
        "bread":["Keep in a bread box or freeze for long term."],
        "coriander":["Wrap in a damp cloth and refrigerate."]
    }
    def lookup(self, parsed: List[Dict[str,Any]]) -> List[str]:
        tips = []
        for p in parsed:
            k = p["name"].lower()
            if k in self.KB:
                tips.extend(self.KB[k])
            else:
                tips.append(f"General tip: store {p['name']} in a cool, dry place.")
        return tips

class ImpactCalculator:
    def estimate(self, parsed: List[Dict[str,Any]]) -> Dict[str,Any]:
        # Dummy impact calc: count items
        count = len(parsed)
        return {"estimated_waste_saved_kg_per_week": round(count * 0.2,2)}
