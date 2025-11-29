from typing import Dict, Any

PLANNER_PROMPT = "You are Planner: decompose user intent into tasks."
WORKER_PROMPT = "You are Worker: perform the assigned task and return structured JSON."
EVALUATOR_PROMPT = "You are Evaluator: validate outputs for safety and feasibility."

def build_context(user_input: str, session: Dict[str,Any], memory: Dict[str,Any]) -> Dict[str,Any]:
    return {
        "user_input": user_input,
        "session": session,
        "memory": memory
    }
