# CoCoControl

A production-grade, modular Python package for automating tasks on CashyOS with Hyprland.

## Installation

```bash
pip install .
```

## Usage

```python
from cococontrol.orchestrator import create_orchestrator

# Initialize orchestrator (mock=False for production)
orch = create_orchestrator(mock=False)

# Example sequence of tasks
tasks = [
    lambda o: print(o.hypr.get_monitors())
]
orch.run_sequence(tasks)
```
