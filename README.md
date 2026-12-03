# StudyMuse

A personal AI study tutor built with Python and Streamlit. The chat can research a topic on the web and explain it in its own words, use your own references, or combine both. Add a public webpage, PDF, text file, or image. You can also search YouTube for an explainer video.

## Important: the AI needs an API key

The app connects to OpenAI's API. An API key is a private password for that service; API usage may cost money and is separate from a ChatGPT subscription. Ask a parent/guardian or teacher to help you create an API key and set a spending limit before using it. Never paste the key into `app.py`, a chat message, or GitHub.

## Run on Windows with Spyder

Spyder is where you edit `app.py`. Run the app from **Anaconda Prompt** or **PowerShell**, not Spyder's green Run button.

1. Install Git if needed: https://git-scm.com/download/win
2. Open Anaconda Prompt (recommended if Spyder came with Anaconda), then run:

   ```powershell
   git clone https://github.com/AadvedMishra/study-ai.git
   cd study-ai
   python -m pip install -r requirements.txt
   ```

3. Set your API key for this terminal window (replace the example with your real key; don't share it):

   ```powershell
   $env:OPENAI_API_KEY="your-key-goes-here"
   ```

4. Start StudyMuse:

   ```powershell
   python -m streamlit run app.py
   ```

5. The app opens in your browser. Open `app.py` in Spyder to edit it; save your changes and refresh the browser.

If `python` is not recognized in Anaconda Prompt, try `py -m pip install -r requirements.txt` and `py -m streamlit run app.py`. The key must be set in the same terminal window that launches Streamlit.

### Optional: save the key locally for Streamlit

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`, replace the placeholder with your key, and restart Streamlit. `.streamlit/secrets.toml` is ignored by Git so it should not be uploaded. Do not commit the real key.

## How it works

- **Find sources on the web:** the AI uses OpenAI's Responses API web-search tool, writes an explanation, and displays available source links.
- **My references:** ask about added website pages, PDF/text files, or images.
- **Web + my references:** combine your material with web research.
- **Video search:** find relevant videos on YouTube.

Website text and uploaded references are sent to the AI provider when used to answer a question. Web-search questions are sent to the AI provider and its web-search tool. Do not upload private, sensitive, or copyrighted material unless you have permission. Scanned PDFs may not contain selectable text; this version does not include OCR. The app does not train a new AI model: StudyMuse is your own study app and tutor experience built on top of an existing AI model.

To choose a different API model, set `OPENAI_MODEL` in the same terminal before launching Streamlit. The default is `gpt-4.1-mini`.
