import time, json
from typing import Dict, Any

def log_event(event_type: str, payload: Dict[str,Any]):
    evt = {
        "ts": time.time(),
        "event_type": event_type,
        "payload": payload
    }
    print("[LOG]", json.dumps(evt))
