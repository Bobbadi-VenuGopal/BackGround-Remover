# BackGround-Remover

This repository contains a simple Streamlit app that removes the background of an uploaded image using the `rembg` package (U^2-Net).

Files added:

- `background_remover/app.py` — Streamlit application. Upload an image, view the original and result, and download a transparent PNG.
- `requirements.txt` — Python dependencies (streamlit, rembg, pillow, numpy).
- `.streamlit/config.toml` — Streamlit configuration for local runs.

Quick start
1. (Optional) Create and activate a virtual environment:

```
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Run the app:

```
streamlit run background_remover/app.py
```

Notes
- The `rembg` package downloads a pretrained model the first time it runs. That may take a moment and requires internet access.
- Output is saved as a PNG with transparency.

If you want a different backend (remote API or more control over the model), I can add options or a settings panel.