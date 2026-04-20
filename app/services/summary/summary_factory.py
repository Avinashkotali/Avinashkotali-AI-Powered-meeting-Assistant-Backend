from app.core.settings import settings
from app.services.summary import groq_summary, local_summary, openai_summary

def summarize(text: str) -> str:
    """
    Auto-selects summary service based on settings.
    """
    provider = settings.summary_provider()

    if provider == "groq":
        print("[SummaryFactory] Using Groq Summary")
        return groq_summary.summarize(text)
    if provider == "openai":
        print("[SummaryFactory] Using OpenAI Summary")
        return openai_summary.summarize(text)

    print("[SummaryFactory] Using Local HuggingFace Summary")
    return local_summary.summarize(text)
