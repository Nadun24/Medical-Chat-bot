"""
Custom Gemini wrapper that works with LangChain
This bypasses all the langchain-google-genai version issues
"""

from google import genai
from google.genai import types
import os
from langchain_core.language_models.llms import LLM
from typing import Optional, List, Any


class GeminiLLM(LLM):
    """Custom Gemini LLM wrapper for LangChain"""

    model_name: str = "gemini-flash-latest"
    temperature: float = 0.7
    google_api_key: Optional[str] = None
    client: Any = None

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Configure Google AI
        api_key = self.google_api_key or os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found")
        self.client = genai.Client(api_key=api_key)

    @property
    def _llm_type(self) -> str:
        return "gemini"

    def _call(
        self,
        prompt: str,
        stop: Optional[List[str]] = None,
        run_manager: Optional[Any] = None,
        **kwargs: Any,
    ) -> str:
        """Call the Gemini API"""
        config = types.GenerateContentConfig(
            temperature=self.temperature,
            max_output_tokens=kwargs.get("max_tokens", 2048),
        )

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt,
            config=config
        )

        return response.text
