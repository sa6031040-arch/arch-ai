# ArchAI Studio

ArchAI Studio is a lightweight Streamlit chat app for architectural engineering and design. The existing dashboard and SketchUp, Revit, and AutoCAD placeholder buttons remain unchanged. The chat backend sends questions to Google's Gemini API; there are no mock answers or paid-service fallbacks.

## Project structure

```text
.
├── app.py              # Dashboard, chat UI, and environment-variable configuration
├── ai.py               # Server-side Gemini API client and error handling
├── requirements.txt    # Streamlit and HTTP client dependencies
├── tests/test_ai.py    # Offline unit tests (HTTP is simulated only inside tests)
├── .gitignore
└── README.md
```

The chat interface and prior demo backend were both in `app.py`. The demo reply function has been removed. The actual API client is now separated into `ai.py` so it can be tested independently.

## Provider recommendation

This version uses Google's Gemini API with `gemini-2.5-flash`, called server-side. It requires a Gemini API key created through Google AI Studio. Google may provide free-tier access, but eligibility, model availability, and quotas can change. Review Google's current pricing and limits before use. To avoid charges, use only free-tier access and do not enable paid billing. This app has no paid fallback; if the API is unavailable or its free quota is exhausted, it displays an error instead of returning a fake answer.

The app sends recent conversation turns to Gemini and gives it instructions for architectural engineering, AutoCAD, SketchUp, Revit, BIM, MEP, interior design, and construction. It does not connect to those programs or inspect or edit their files. AI output is general guidance, not a substitute for project-specific code checks or qualified engineering review.

## Configure the API key securely

The key is read only from the server environment as `GEMINI_API_KEY`; it is not embedded in source code, sent to browser JavaScript, or placed in the request URL. Do not commit keys into GitHub.

### GitHub Codespaces or another cloud environment

Set `GEMINI_API_KEY` in the environment's secret settings, then restart the app. For a temporary Codespaces session, you can enter the key into the terminal without putting it into a file:

```bash
export GEMINI_API_KEY="your-key-here"
```

Optionally choose the model through `GEMINI_MODEL`; otherwise the app uses `gemini-2.5-flash`:

```bash
export GEMINI_MODEL="gemini-2.5-flash"
```

Avoid committing `.env` files or typing a real key into a shared/public terminal. `.gitignore` already excludes `.streamlit/secrets.toml`, but this app intentionally reads environment variables as requested.

For Streamlit Community Cloud, add `GEMINI_API_KEY` and optionally `GEMINI_MODEL` in the app's deployment environment/secrets settings. Do not put the key in repository files.

## Run the application

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open the URL printed by Streamlit. In Codespaces, open the forwarded port (usually 8501) from the **Ports** tab. If no key is configured, chat input is disabled and the app explains how to configure it; it does not pretend an AI response was generated.

## Test

Run offline unit tests (these simulate HTTP only to test request formatting and error handling; they do not generate or show mock chat answers):

```bash
python -m unittest discover -s tests -v
```

A live-provider test requires your own `GEMINI_API_KEY` and internet connection. To test it manually:

1. Set the key as an environment variable and start the app.
2. Ask: **“How should I coordinate a Revit BIM model with MEP?”**
3. Ask a follow-up question and confirm the earlier turns remain in the conversation.
4. Try questions about AutoCAD workflows, SketchUp modeling concepts, interior design, and construction sequencing. The assistant can explain workflows but cannot operate those applications.
5. Use **Clear conversation** to reset the visible history.
6. To test error handling, temporarily use an invalid key or exceed the provider's quota. The app should show an error and should not produce a mock answer.

I cannot run a live model call here because no API key was provided. The automated test file is included, but it should be run in your cloud environment after installing requirements.

Conversation history is retained in Streamlit session state for the browser session. Up to the latest 12 chat messages are sent to the model on each request. Avoid sending confidential project information unless you have checked the provider's data terms.

## Scope

PDF/image uploads and working SketchUp, Revit, and AutoCAD integrations are not included. The software buttons remain explicit placeholders. The app does not save conversations permanently.
