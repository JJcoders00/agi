from abc import ABC, abstractmethod
from typing import Any


class FoundationModel(ABC):
    """Abstract interface for underlying foundation models (LLMs, VLMs)."""

    @abstractmethod
    def generate(self, prompt: str, **kwargs: Any) -> str:
        """Generate text from the model."""
        pass

    @abstractmethod
    def embed(self, text: str) -> list[float]:
        """Generate embeddings from the model."""
        pass
