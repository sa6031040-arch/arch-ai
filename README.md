# ArchAI Studio

ArchAI Studio is a lightweight starter web app for architectural design conversations. It uses Streamlit and needs no paid API key or large local AI model.

## What works

- A ChatGPT-style chat area with a working message input.
- Rule-based architectural demo replies about plans, interiors, elevations, daylight, and materials.
- Conversation history is kept in Streamlit session state while the current browser session is active. Use **Clear conversation** to start over.
- Separate SketchUp, Revit, and AutoCAD buttons remain visible, but each is clearly marked as not implemented.

**Important:** The current assistant is a rule-based mock, not a real AI model. Replies are generated from simple built-in topic checks. No external service, paid API, or API key is used. It is for early design brainstorming, not code-compliant or structural engineering advice. Conversation history is temporary and is not saved to a database.

## Run in a cloud development environment

The app is small and does not install a large model on your laptop. GitHub Codespaces or another cloud Python environment works well.

1. Open this repository in your cloud development environment.
2. In its terminal, install the dependency:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the app:

   ```bash
   streamlit run app.py
   ```

4. Open the preview URL. In Codespaces, open the forwarded port shown in the **Ports** tab (usually 8501).

## Test the chat

1. Enter a question such as **“How should I organize a small apartment floor plan?”** and press Enter.
2. Confirm your message and a clearly labeled demo response appear in the chat.
3. Try **“What should I consider for a west-facing elevation?”** to see a different topic-specific response.
4. Send another message and confirm the earlier conversation remains visible.
5. Select **Clear conversation** and confirm the chat history disappears.
6. Click each design-software button to confirm it says the integration is not implemented.

No SketchUp, Revit, or AutoCAD integration, file upload, persistent storage, or real AI connection is part of this step.
