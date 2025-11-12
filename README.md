# Movie Recommender System

A scalable AI/ML recommender engine (collaborative filtering) showcasing production code, cloud readiness, and modular design.

## How to Run

1. Download MovieLens data and preprocess:
    ```
    python scripts/ingest_data.py
    python scripts/train_model.py
    ```
2. Start FastAPI server:
    ```
    uvicorn app.api:app --reload
    ```
3. Optionally, launch the Streamlit frontend:
    ```
    streamlit run frontend/streamlit_app.py
    ```

## Directory Layout

Refer to the project structure.

## Features
- API serving recommendations
- Modular codebase
- Docker ready
- CI/CD ready
