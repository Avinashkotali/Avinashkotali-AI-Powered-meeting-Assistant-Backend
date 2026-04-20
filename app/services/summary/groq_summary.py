from openai import OpenAI

from app.core.settings import settings


def summarize(text: str) -> str:
    """
    Summarize meeting transcript using Groq's OpenAI-compatible chat API.
    """
    if not text or len(text.strip()) < 50:
        return text

    client = OpenAI(
        api_key=settings.GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1",
    )

    print(f"[GroqSummary] Sending to Groq model: {settings.GROQ_SUMMARY_MODEL}")

    response = client.chat.completions.create(
        model=settings.GROQ_SUMMARY_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert meeting notes assistant. "
                    "Summarize the meeting transcript clearly and concisely. "
                    "Focus on decisions made, key discussion points, action items, and outcomes."
                ),
            },
            {
                "role": "user",
                "content": f"Please summarize this meeting transcript:\n\n{text}",
            },
        ],
        max_tokens=500,
        temperature=0.3,
    )

    summary = response.choices[0].message.content.strip()
    print("[GroqSummary] Done.")
    return summary
