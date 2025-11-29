from typing import Dict, Any

class SessionMemory:
    def __init__(self):
        self.sessions = {}

    def get(self, session_id: str) -> Dict[str, Any]:
        return self.sessions.get(session_id, {"inventory":[], "context":{}})

    def set(self, session_id: str, data: Dict[str, Any]):
        self.sessions[session_id] = data

    def clear(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]
