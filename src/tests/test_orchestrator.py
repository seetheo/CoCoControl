# Tests for orchestrator.py
import pytest

from cococontrol.orchestrator import create_orchestrator

def test_orchestrator_instantiation():
    orch = create_orchestrator(mock=True)
    assert orch.hypr is not None
