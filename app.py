# --- Imports ---
import os
import pandas as pd
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# --- Initialize the Flask App ---
app = Flask(__name__)
# Enable CORS for smooth cross-origin requests from the frontend
CORS(app)

# --- Load Model Artifacts (Done ONCE at startup) ---
MODEL_DIR = './model_artifacts'

try:
    symptoms_df = pd.read_parquet(os.path.join(MODEL_DIR, 'processed_diseases.parquet'))
    symptom_embeddings = np.load(os.path.join(MODEL_DIR, 'symptom_embeddings.npy'))
    model = SentenceTransformer('paraphrase-MiniLM-L3-v2')
    print("✅ Model artifacts loaded successfully!")
except FileNotFoundError:
    print("❌ Error: Model artifacts not found.")
    model = None
    symptoms_df = None
    symptom_embeddings = None

# --- Helper Functions (Your existing functions are great, no changes needed) ---
def preprocess_text(text):
    return text.lower().strip()

def find_top_diseases(query, top_k=5):
    if model is None or symptoms_df is None:
        return []
    query_processed = preprocess_text(query)
    query_embedding = model.encode(query_processed)
    similarities = cosine_similarity([query_embedding], symptom_embeddings).flatten()
    top_k_indices = np.argsort(similarities)[::-1][:top_k]
    results = []
    for idx in top_k_indices:
        row = symptoms_df.iloc[idx]
        results.append({
            'Name': row['Name'],
            'Symptoms': row['Symptoms'],
            'Treatments': row['Treatments'],
            'Contagious': bool(row['Contagious']),
            'Chronic': bool(row['Chronic']),
            'Similarity': round(float(similarities[idx]), 4)
        })
    return results

# --- Define API Routes ---

# MODIFICATION 1: The root route is now just a status check.
@app.route('/')
def home():
    """A simple endpoint to confirm the API is running."""
    return "NLP Disease Diagnosis API is running!"

@app.route('/healthz')
def health_check():
    """A simple health check endpoint for Render."""
    return "OK", 200

@app.route('/predict', methods=['POST'])
def predict():
    """The main prediction endpoint."""
    data = request.get_json()
    if not data or 'symptoms' not in data:
        return jsonify({'error': 'Invalid input. "symptoms" key is required.'}), 400
    query = data['symptoms']
    top_k = data.get('top_k', 5)
    predictions = find_top_diseases(query, top_k)
    return jsonify(predictions)

# --- Run the App ---
if __name__ == '__main__':
    # MODIFICATION 2: Run on port 5001 to avoid conflicts with the frontend.
    app.run(debug=True, port=5001)