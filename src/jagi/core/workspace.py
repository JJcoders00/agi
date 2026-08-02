from abc import ABC, abstractmethod
from typing import Any


class WorkspaceManager(ABC):
    """Abstract interface for managing the bounded working memory."""

    @abstractmethod
    def route_to_workspace(self, current_workspace: list[Any], new_items: list[Any], context: dict[str, Any]) -> list[Any]:
        """
        Decide which items enter, remain in, or leave the workspace.
        Must return the new state of the workspace.
        """
        pass
