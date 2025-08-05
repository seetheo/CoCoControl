"""
Module: hyprctl_api – real/mock interface to Hyprland's hyprctl.
"""
import sh
from typing import List, Dict, Any
from .error_handler import retry_with_backoff

class HyprctlAPI:
    """
    Real implementation using python-sh to call hyprctl commands.
    """
    def get_monitors(self) -> List[Dict[str, Any]]:
        output = sh.hyprctl('-j', 'monitors')
        # TODO: parse JSON
        return []

class MockHyprctlAPI(HyprctlAPI):
    """Mock returns static monitor data for testing."""
    def get_monitors(self) -> List[Dict[str, Any]]:
        return [{'name': 'Mock', 'width': 1920, 'height': 1080}]


def create_hyprctl_api(mock: bool = False) -> HyprctlAPI:
    return MockHyprctlAPI() if mock else HyprctlAPI()
