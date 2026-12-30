
import time

from app.providers import ask_openai, ask_gemini


def generate_response(prompt: str):

    errors = []
    start_time = time.time()

    try:
        answer = ask_openai(prompt)

        return {
            "answer": answer,
            "provider": "OpenAI",
            "fallback_used": False,
            "latency_seconds": round(
                time.time() - start_time, 3
            )
        }

    except Exception as error:
        errors.append({
            "provider": "OpenAI",
            "error": str(error)
        })

    try:
        answer = ask_gemini(prompt)

        return {
            "answer": answer,
            "provider": "Gemini",
            "fallback_used": True,
            "latency_seconds": round(
                time.time() - start_time, 3
            )
        }

    except Exception as error:
        errors.append({
            "provider": "Gemini",
            "error": str(error)
        })

    return {
        "answer": None,
        "provider": None,
        "fallback_used": True,
        "latency_seconds": round(
            time.time() - start_time, 3
        ),
        "error": "All AI providers failed",
        "details": errors
    }
