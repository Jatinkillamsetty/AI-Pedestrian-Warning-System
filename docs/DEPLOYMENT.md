# Deployment Guide

## Local Streamlit Dashboard

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Docker Compose

```bash
docker compose up --build
```

Open `http://localhost:8501`.

## Vercel Serverless Web UI

Configured via `vercel.json` targeting `api/index.py` with `yolov8n.onnx` inference and browser webcam support.
