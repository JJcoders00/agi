from typing import Any

import litellm

from jagi.core.models import FoundationModel


class LiteLLMModel(FoundationModel):
    """
    FoundationModel implementation using LiteLLM to support multiple providers
    (OpenAI, Anthropic, Gemini, Ollama, etc.) through a unified interface.
    """

    def __init__(self, model_name: str, **kwargs: Any):
        self.model_name = model_name
        self.default_kwargs = kwargs

    def generate(self, prompt: str, **kwargs: Any) -> str:
        # Merge default kwargs with per-call kwargs
        call_kwargs = {**self.default_kwargs, **kwargs}

        response = litellm.completion(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}],
            **call_kwargs
        )

        return response.choices[0].message.content or ""

    def embed(self, text: str) -> list[float]:
        # Implementation for embeddings using litellm
        response = litellm.embedding(
            model=self.model_name,
            input=[text]
        )
        return response.data[0]["embedding"] # type: ignore
