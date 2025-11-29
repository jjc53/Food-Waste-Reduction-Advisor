from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.memory.session_memory import SessionMemory
from project.core.context_engineering import build_context
from project.core.observability import log_event

class MainAgent:
    def __init__(self):
        self.planner = Planner()
        self.worker = Worker()
        self.evaluator = Evaluator()
        self.sessions = SessionMemory()

    def handle_message(self, user_input: str, session_id: str = "default"):
        # Build context and memory
        session = self.sessions.get(session_id)
        memory = {}  # placeholder for persistent memory
        log_event("received_input", {"session": session_id, "input": user_input})
        # Planner
        plan = self.planner.plan(user_input, session, memory)
        log_event("plan_created", plan)
        # Worker
        worker_output = self.worker.handle_tasks(plan, session, memory)
        log_event("worker_output", worker_output)
        # Evaluator
        final = self.evaluator.evaluate(worker_output, session, memory)
        log_event("final_output", final)
        return final

def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
