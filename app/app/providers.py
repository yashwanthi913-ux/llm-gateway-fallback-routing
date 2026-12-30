
from openai import OpenAI
from google import genai

from app.config import (
    OPENAI_API_KEY,
    GEMINI_API_KEY,
    OPENAI_MODEL,
    GEMINI_MODEL,
    REQUEST_TIMEOUT
)

openai_client = (
    OpenAI(
        api_key=OPENAI_API_KEY,
        timeout=REQUEST_TIMEOUT
    )
    if OPENAI_API_KEY else None
)

gemini_client = (
    genai.Client(api_key=GEMINI_API_KEY)
    if GEMINI_API_KEY else None
)


def ask_openai(prompt: str) -> str:

    if not openai_client:
        raise RuntimeError("OpenAI API key is missing")

    response = openai_client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response.choices[0].message.content

    if not answer:
        raise RuntimeError("OpenAI returned an empty response")

    return answer


def ask_gemini(prompt: str) -> str:

    if not gemini_client:
        raise RuntimeError("Gemini API key is missing")

    response = gemini_client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response")

    return response.text
