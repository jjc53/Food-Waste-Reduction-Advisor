import uuid
from typing import Dict, Any

def make_message(from_agent: str, to_agent: str, task: str, payload: Dict[str,Any], context: Dict[str,Any]=None) -> Dict[str,Any]:
    return {
        "message_id": str(uuid.uuid4()),
        "from": from_agent,
        "to": to_agent,
        "task": task,
        "payload": payload,
        "context": context or {}
    }
