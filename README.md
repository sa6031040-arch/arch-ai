# ArchAI Studio

A small first step toward a personal architectural design assistant. This starter provides a web dashboard, a chat-shaped interface, and separate SketchUp, Revit, and AutoCAD buttons.

## What works right now

- The Streamlit dashboard runs in a browser.
- You can type messages and see them in the chat history for the current session.
- The three design-software buttons show a clear message that those integrations are not implemented.
- Chat replies are labeled local demo replies. There is no AI model, paid API, or software integration connected yet.

PDF/image uploads and design assistance are intentionally left for later steps.

## Run in a cloud development environment

The project is small, so it avoids installing a large AI model on your laptop. You can use GitHub Codespaces or another cloud Python environment.

1. Open this repository in a cloud development environment.
2. In the terminal, install the one dependency:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the website:

   ```bash
   streamlit run app.py
   ```

4. Open the preview URL provided by the environment.

For GitHub Codespaces, use the **Ports** tab and open the forwarded port shown for Streamlit (usually 8501).

## Beginner-friendly next steps

1. Make the dashboard and chat layout comfortable to use.
2. Add floor-plan uploads for PDFs and images, then show the uploaded file without claiming to interpret it.
3. Add a free/open-source AI option and clearly explain any hosting or setup requirements before connecting it.
4. Investigate each design-software integration separately. Keep it marked as unavailable until there is a tested connection.
