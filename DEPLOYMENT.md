# Deploy StudyMuse to Streamlit Community Cloud

## 1. Open the deployment page

Use this direct deploy link:

https://share.streamlit.io/deploy?repository=AadvedMishra/study-ai&branch=main&mainModule=app.py

Sign in with GitHub and authorize Streamlit Community Cloud.

## 2. Choose the app settings

- Repository: `AadvedMishra/study-ai`
- Branch: `main`
- Main file path: `app.py`
- App URL: choose a unique name

## 3. Add the private API key

Before starting the app, open **Advanced settings > Secrets** and add:

```toml
OPENAI_API_KEY = "paste-your-real-key-here"
```

Never paste this key into GitHub code or an issue. Set a usage and spending limit with your OpenAI account.

## 4. Deploy

Click **Deploy**. Streamlit Community Cloud will install `requirements.txt` and launch `app.py`.

## Free-tier notes

Community Cloud apps can sleep when inactive and may be removed or limited if the hosting platform changes its limits. If the deployment asks for payment or a verification step, stop and ask a parent or teacher for help.
