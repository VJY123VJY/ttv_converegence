import uuid
from dataclasses import dataclass, field
from typing import Dict, Any, Optional

@dataclass
class TantraExecutionContract:
    execution_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    enforcement_token: str = field(default_factory=lambda: str(uuid.uuid4()))
    trace_continuity: Dict[str, Any] = field(default_factory=dict)
    prompt: str = ""
    engine_preference: str = "auto"  # 'indigenous' or 'external'
    
    def to_dict(self):
        return {
            "execution_id": self.execution_id,
            "enforcement_token": self.enforcement_token,
            "prompt": self.prompt,
            "engine_preference": self.engine_preference
        }
