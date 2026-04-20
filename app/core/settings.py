import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "").strip()
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "").strip()
    USE_OPENAI: bool = os.getenv("USE_OPENAI", "false").lower() == "true"
    USE_GROQ: bool = os.getenv("USE_GROQ", "false").lower() == "true"
    WHISPER_MODEL: str = os.getenv("WHISPER_MODEL", "base")
    SUMMARY_MODEL: str = os.getenv("SUMMARY_MODEL", "facebook/bart-large-cnn")
    GROQ_SUMMARY_MODEL: str = os.getenv("GROQ_SUMMARY_MODEL", "llama-3.1-8b-instant").strip()

    def use_openai(self) -> bool:
        """Returns True only if key is set AND USE_OPENAI flag is true."""
        return bool(self.OPENAI_API_KEY) and self.USE_OPENAI

    def use_groq(self) -> bool:
        """Returns True only if key is set AND USE_GROQ flag is true."""
        return bool(self.GROQ_API_KEY) and self.USE_GROQ

    def summary_provider(self) -> str:
        """
        Summary preference order:
        1. Groq when explicitly enabled
        2. OpenAI when explicitly enabled
        3. Local HuggingFace fallback
        """
        if self.use_groq():
            return "groq"
        if self.use_openai():
            return "openai"
        return "local"

settings = Settings()
