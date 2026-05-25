# Calories Burnt Prediction using Machine Learning 🔥

An end-to-end Machine Learning project that predicts the number of calories a user burns during a workout. This project uses an advanced **XGBoost Regressor**, served via a **FastAPI** backend, and consumed by a sleek, interactive **Streamlit** frontend.

## 🌟 Features
- **Predictive ML Model:** Built with XGBoost and scikit-learn, tuned for accuracy.
- **RESTful API:** A FastAPI backend that handles inference dynamically.
- **Premium UI:** A fully interactive Streamlit web dashboard.
- **Product-Minded Input:** Uses practical features that real users know (Weight, Duration, Heart Rate, etc.).

## 🚀 Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
# (Ensure you have fastapi, uvicorn, streamlit, xgboost, scikit-learn, pandas installed)
```

### 2. Start the Backend API (FastAPI)
```bash
python -m uvicorn api:app --reload --host 127.0.0.1 --port 8000
```

### 3. Start the Frontend Dashboard (Streamlit)
```bash
python -m streamlit run dashboard.py
```
Open `http://localhost:8501` to view the app!

## 🧠 Architecture
- **Model:** XGBoost
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Data Prep:** Pandas & scikit-learn (StandardScaler)

<img width="1899" height="923" alt="Screenshot 2026-05-25 221124" src="https://github.com/user-attachments/assets/a3483f28-543b-4d9a-8f3f-7b1483c32102" />
<img width="1901" height="926" alt="Screenshot 2026-05-25 221137" src="https://github.com/user-attachments/assets/b1add3b1-8fef-48f9-ab3d-307d91b76424" />

