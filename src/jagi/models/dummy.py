from typing import Any, List
from jagi.core.models import FoundationModel

class DummyFoundationModel(FoundationModel):
    def generate(self, prompt: str, **kwargs: Any) -> str:
        return f"Generated response for: {prompt}"

    def embed(self, text: str) -> List[float]:
        return [0.1, 0.2, 0.3]
