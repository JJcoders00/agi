from typing import Any

from jagi.core.models import FoundationModel


class MockModel(FoundationModel):
    """
    A deterministic Mock model for infrastructure and unit testing.
    Raises NotImplementedError if an unconfigured prompt is encountered
    to prevent silent placeholder failures during scientific runs.
    """
    def __init__(self, responses: dict[str, str] | None = None):
        self.responses = responses or {}

    def generate(self, prompt: str, **kwargs: Any) -> str:
        for keyword, response in self.responses.items():
            if keyword in prompt:
                return response

        raise NotImplementedError(
            f"MockModel does not have a configured response for prompt: {prompt[:50]}..."
        )

    def embed(self, text: str) -> list[float]:
        # Return a simple deterministic vector based on text length for testing
        return [float(len(text))] * 768
