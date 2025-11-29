from typing import Dict, Any

class Evaluator:
    """
    Evaluator agent: validates outputs and returns final user-ready responses.
    """
    def __init__(self):
        pass

    def evaluate(self, worker_output: Dict[str, Any], session: Dict[str, Any], memory: Dict[str, Any]) -> Dict[str, Any]:
        # Minimal safety and feasibility checks for demo.
        response = {}
        if "recipes" in worker_output:
            recipes = worker_output["recipes"]
            # Simple ranking by use of parsed ingredients
            response_text = "Suggested recipes:\\n"
            for r in recipes[:3]:
                response_text += f"- {r.get('title')} (uses: {', '.join(r.get('uses',[]))})\\n"
            response["response"] = response_text
        elif "storage" in worker_output:
            tips = worker_output["storage"]
            response["response"] = "Storage tips:\\n" + "\\n".join([f\"- {t}\" for t in tips])
        elif "spoilage" in worker_output:
            spoil = worker_output["spoilage"]
            response["response"] = "Spoilage estimates:\\n" + "\\n".join([f\"- {k}: {v['days_left']} days (conf {v['confidence']})\" for k,v in spoil.items()])
        else:
            response["response"] = "I couldn't find a direct answer. Here's what I have: " + str(worker_output.get("info",""))
        # attach impact if present
        if "impact" in worker_output:
            response["impact"] = worker_output["impact"]
        return response
