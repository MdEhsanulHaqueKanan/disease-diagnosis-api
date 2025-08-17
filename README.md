# NLP-Powered Disease Diagnosis System (API)

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0+-black?style=for-the-badge&logo=flask)
![Docker](https://img.shields.io/badge/Docker-20.10+-blue?style=for-the-badge&logo=docker)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render)

This repository contains the backend API for the NLP-Powered Disease Diagnosis System. It is a containerized Flask application that exposes a JSON endpoint to perform semantic similarity searches on disease symptoms. This API is designed to be consumed by a separate frontend client.

---

## 📸 Application Preview

![Application Screenshot of the app's UI](/screenshots/sypmtom_checker.png)

---

## ► Live Application (Frontend)

This API powers a modern React frontend. You can interact with the full, live application via the link below.

**[► View the Live Application on Vercel](https://symptom-checker-frontend-ten.vercel.app/)**

*(Note: This API is hosted on a free tier and may take up to 50 seconds to "wake up" on the first request from the frontend.)*

---

## 🏛️ Decoupled Architecture & Project Links

This API is the backend service for a full-stack, decoupled MLOps system. The frontend and backend are developed and deployed independently for maximum scalability and maintainability.

*   **Backend API (This Repository):** A containerized Flask API that handles the NLP model and predictions, deployed on **Render**.
    *   **[📂 API Source Code](https://github.com/MdEhsanulHaqueKanan/disease-diagnosis-api)** *(You are here)*
*   **Frontend:** A modern React + TypeScript application deployed on **Vercel**.
    *   **[📂 Frontend Source Code](https://github.com/MdEhsanulHaqueKanan/symptom-checker-frontend)**
*   **Original Monolithic Project:** The initial project that included the data science, model creation, and an integrated UI.
    *   **[📂 Original Project Source Code](https://github.com/MdEhsanulHaqueKanan/disease-diagnosis-system)**

---

## 🏆 Key Results & Achievements

This backend demonstrates a full range of MLOps skills, from development to deployment and production optimization, yielding several key engineering outcomes:

*   **Production Optimization:** Reduced the core model's memory footprint by **~75%** (from `90MB` to `22MB`) to successfully deploy the application on a resource-constrained **512MB RAM** cloud server.
*   **Cost-Effective Deployment:** Engineered the application to operate entirely on a **100% cost-free infrastructure** (Render's free tier).
*   **High-Performance API:** Achieved **sub-second API response times** for real-time predictions by pre-loading all model artifacts at application startup.
*   **End-to-End Containerization:** Designed a multi-stage `Dockerfile` to create a lightweight, portable, and reproducible image of the application, a core practice for modern DevOps.

---

## 🛠️ Tech Stack

### **Data Science & Machine Learning**
*   **Python:** Core programming language.
*   **Pandas:** For data manipulation and analysis.
*   **Sentence-Transformers:** For generating high-quality semantic embeddings.
*   **Scikit-learn:** For calculating cosine similarity.
*   **Jupyter Notebook:** For interactive development and model processing.

### **Backend & Deployment**
*   **Flask:** A lightweight web framework for building the JSON API.
*   **Gunicorn:** A production-grade WSGI server.
*   **Docker:** For containerizing the application.
*   **Render:** A cloud platform for deploying the containerized application.

---

## 🏛️ API Architecture

This project follows a professional, industry-standard architecture that separates data science from the live serving application.

```
disease-diagnosis-api/
│
├── notebook/
│   └── data_exploration_and_modeling.ipynb
│
├── model_artifacts/
│   ├── processed_diseases.parquet
│   └── symptom_embeddings.npy
│
├── static/
│   └── styles.css
│
├── templates/
│   └── index.html
│
├── .gitignore
├── app.py
├── Dockerfile
└── requirements.txt
```


### **The "Two-Phase" Philosophy**
1.  **Phase 1 (Development - The Notebook):** The notebook handles all heavy-lifting: data loading, cleaning, and the computationally expensive process of generating embeddings. Its final output is the lightweight **model artifacts**.
2.  **Phase 2 (Production - The Flask API):** The `app.py` is a lightweight server. It simply loads the pre-computed artifacts once at startup and uses them to serve predictions quickly via a `/predict` endpoint.

---

## 🚀 Running the API Locally

To run this API on your local machine, follow these steps:

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/MdEhsanulHaqueKanan/disease-diagnosis-api.git
    cd disease-diagnosis-api
    ```

2.  **Create and Activate a Virtual Environment**
    ```bash
    # Create the virtual environment
    python -m venv venv

    # Activate it (on Windows)
    venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Flask API Server**
    ```bash
    python app.py
    ```

5.  **Access the API**
    The API will be running at `http://127.0.0.1:5001`. You can test the `/predict` endpoint using tools like Postman or by running the [frontend application](https://github.com/MdEhsanulHaqueKanan/symptom-checker-frontend) locally.
