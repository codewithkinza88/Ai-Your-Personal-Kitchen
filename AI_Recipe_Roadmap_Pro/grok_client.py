import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

DEFAULT_MODEL = "grok-4.6"
XAI_BASE_URL = "https://api.x.ai/v1"


class GrokClient:
    """Thin client for xAI's OpenAI-compatible API."""

    def __init__(self):
        api_key = os.getenv("XAI_API_KEY")

        if not api_key:
            try:
                import streamlit as st
                api_key = st.secrets.get("XAI_API_KEY")
            except Exception:
                pass

        if not api_key:
            raise ValueError(
                "XAI_API_KEY is missing. Add it to .env locally or to Streamlit Cloud Secrets."
            )

        self.model = os.getenv("XAI_MODEL", DEFAULT_MODEL)
        self.client = OpenAI(
            api_key=api_key,
            base_url=XAI_BASE_URL,
        )

    def generate(self, prompt: str) -> str:
        response = self.client.responses.create(
            model=self.model,
            input=prompt,
        )
        return response.output_text.strip()
