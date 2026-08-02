from typing import Any

from jagi.core.workspace import WorkspaceManager


class FIFOWorkspaceManager(WorkspaceManager):
    """A workspace manager that strictly enforces a capacity limit using FIFO replacement."""

    def __init__(self, capacity: int = 5):
        self.capacity = capacity

    def route_to_workspace(self, current_workspace: list[Any], new_items: list[Any], context: dict[str, Any]) -> list[Any]:
        """Add new items, dropping the oldest if capacity is exceeded."""
        workspace = current_workspace.copy()
        for item in new_items:
            workspace.append(item)

        # Enforce FIFO capacity limit
        if len(workspace) > self.capacity:
            workspace = workspace[-self.capacity:]

        return workspace
