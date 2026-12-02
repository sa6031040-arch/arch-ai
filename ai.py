"""Server-side client for Google's Gemini generateContent API."""

import requests

API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
SYSTEM_INSTRUCTION = """You are ArchAI Studio, a practical assistant for architectural engineering and design.
Help users understand architecture, AutoCAD, SketchUp, Revit, BIM, MEP, interior design, and construction.
Explain technical ideas clearly, especially for beginners, and ask clarifying questions when project context is missing.
Do not claim to operate AutoCAD, SketchUp, Revit, or other software or to inspect/edit files; this app has no such integrations.
Do not invent code citations, product specifications, dimensions, or engineering calculations. Explain that regulations depend
on location and advise review by qualified local professionals for structural, fire/life-safety, accessibility, and MEP decisions.
Treat your responses as general information, not construction documents or professional approval."""


class GeminiAPIError(Exception):
    """A concise error safe to display in the chat interface."""


def generate_reply(messages, api_key, model="gemini-2.5-flash"):
    """Ask Gemini using recent conversation turns and return its text answer."""
    if not api_key:
        raise GeminiAPIError("GEMINI_API_KEY is not configured on the server.")

    contents = []
    for message in messages[-12:]:
        role = "model" if message["role"] == "assistant" else "user"
        contents.append({"role": role, "parts": [{"text": message["content"]}]})

    try:
        response = requests.post(
            API_URL.format(model=model),
            headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
            json={
                "systemInstruction": {"parts": [{"text": SYSTEM_INSTRUCTION}]},
                "contents": contents,
                "generationConfig": {"temperature": 0.5, "maxOutputTokens": 1200},
            },
            timeout=60,
        )
    except requests.RequestException as exc:
        raise GeminiAPIError(
            "Could not reach Gemini. Check the server's internet connection and try again."
        ) from exc

    if response.status_code == 429:
        raise GeminiAPIError(
            "Gemini's free-tier quota or rate limit was reached. Check your Google AI Studio quota and try again later."
        )
    if response.status_code in (401, 403):
        raise GeminiAPIError(
            "Gemini rejected the API key. Check that GEMINI_API_KEY is valid and enabled for the Gemini API."
        )
    if not response.ok:
        raise GeminiAPIError(
            f"Gemini returned an error (HTTP {response.status_code}). Check model availability and try again."
        )

    try:
        data = response.json()
        answer = data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except (ValueError, KeyError, IndexError, TypeError, AttributeError) as exc:
        raise GeminiAPIError("Gemini returned an unexpected response. Please try again.") from exc

    if not answer:
        raise GeminiAPIError("Gemini returned an empty answer. Please try again.")
    return answer
