# Deploy StudyMuse to Streamlit Community Cloud

## Configure the app entry point

The custom cursor glow needs the `streamlit_app.py` entry point. If you already deployed the app with `app.py`, open your app's **Settings → General** in Streamlit Community Cloud and change **Main file path** to `streamlit_app.py`, then save. The wrapper runs `app.py` and adds the pointer-following glow overlay.

You can also create a new deployment with this link:

https://share.streamlit.io/deploy?repository=AadvedMishra/study-ai&branch=main&mainModule=streamlit_app.py

## Add the private API key

In **Advanced settings → Secrets**, add:

```toml
OPENAI_API_KEY = "paste-your-real-key-here"
```

Never put the key in GitHub code or share it. Set an appropriate usage limit before using the app.

## Deploy

Choose repository `AadvedMishra/study-ai`, branch `main`, and main file `streamlit_app.py`, then click **Deploy**. Streamlit installs the dependencies from `requirements.txt`.
