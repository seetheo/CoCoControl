"""
Central orchestrator coordinating all tool APIs.
"""
from typing import List, Any
from .hyprctl_api import create_hyprctl_api
from .grim_api import create_grim_api
# ... import other create_*_api factories ...

class Orchestrator:
    """
    Provides high-level workflows by composing individual tool APIs.
    """
    def __init__(self, mock: bool = False) -> None:
        """
        Initialize each tool API (real or mock).
        """
        self.hypr = create_hyprctl_api(mock)
        self.grim = create_grim_api(mock)
        # ... initialize other APIs ...

    def run_sequence(self, sequence: List[Any]) -> None:
        """
        Execute a sequence of tasks (predefined callables or commands).
        """
        for task in sequence:
            task(self)

# Factory function

def create_orchestrator(mock: bool = False) -> Orchestrator:
    """Return a real or mock-capable orchestrator."""
    return Orchestrator(mock)
