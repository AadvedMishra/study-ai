# Study Buddy

A small beginner-friendly study app made with Python and Streamlit. It lets students paste notes or upload a text/PDF file, search their notes, make simple flashcards and quizzes, search Google, and find explanatory videos on YouTube.

## Run on Windows with Spyder

Spyder is fine for editing the Python file. Streamlit apps need to be started from a terminal (such as Anaconda Prompt), rather than using Spyder's green Run button.

1. Install Git if you do not already have it: https://git-scm.com/download/win
2. Open **Anaconda Prompt** (or PowerShell if Python is on PATH).
3. Clone the project and enter its folder:

   ```powershell
   git clone https://github.com/AadvedMishra/study-ai.git
   cd study-ai
   ```

4. Install the app packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the app:

   ```powershell
   python -m streamlit run app.py
   ```

6. The app should open in your browser. To edit it, open `app.py` in Spyder. After saving edits, refresh the browser tab.

If `python` is not recognized, try `py -m pip install -r requirements.txt` and `py -m streamlit run app.py`. If you use Anaconda, run the commands in **Anaconda Prompt** so they use the same Python environment as your Spyder installation.

## What the first version does

- **Use my sources:** Paste notes or upload a `.txt` or PDF.
- **Ask:** Finds matching sentences in your notes. This is basic keyword matching, not an AI-generated answer.
- **Flashcards and quiz:** Creates simple fill-in-the-blank practice from longer words in your notes.
- **Search the web:** Opens a Google search when you choose web mode.
- **Find a video:** Opens YouTube search results for a student-friendly explanation.

This version does not need an AI API key. Notes are used by the app while it is running; web searches only happen when you choose a web-search button. Uploaded PDFs are read with the `pypdf` package.

## About AI API keys

An API key is a secret credential that lets an app connect to an online AI provider. Some providers charge for use. This starter does not use one. Never put a private API key in a public GitHub repository or browser code.
