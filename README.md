# ✈️ Flight Delay Predictor

A simple Streamlit web app that predicts whether a flight will be delayed based on a saved machine learning model (`flight_delay_model.pkl`). This repository contains `app.py` which builds the UI and loads the model.

---

## 🚀 Quick Start (Windows)

1. Open Command Prompt in the project folder (e.g., `C:\Users\hp\Downloads`).
2. Create a virtual environment:

```powershell
py -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```powershell
py -m pip install -r requirements.txt
```

4. Run the app locally:

```powershell
py -m streamlit run app.py --server.headless false
```

5. Open your browser at: `http://localhost:8501` (Streamlit usually opens it automatically).

---

## 📁 Files you need
- `app.py` — Streamlit app source
- `flight_delay_model.pkl` — Pickled scikit-learn model (must be in the same folder). If your model file is large (>=50MB) consider using [Git LFS](https://git-lfs.github.com/) to track it.
- `requirements.txt` — Python dependencies

---

## ☁️ Deploying to Streamlit Community Cloud
1. Push the repo to GitHub (include `app.py`, `requirements.txt`, and `flight_delay_model.pkl`).
2. Go to https://share.streamlit.io and connect your GitHub repo.
3. Choose the branch and `app.py` as the entrypoint, then deploy.

---

## ⚠️ Troubleshooting
- If `python` is not recognized, use the `py` launcher as shown above.
- If the browser doesn't open, go to `http://localhost:8501` manually.
- Ensure `flight_delay_model.pkl` uses a compatible scikit-learn version with your environment.

---

## 💡 Tips
- To generate `requirements.txt` from your current env: `py -m pip freeze > requirements.txt`.
- For quick sharing without deployment services, use `ngrok` to expose your local port.

---

If you want, I can also create a small `Procfile` or a GitHub-ready `.gitignore` for you.