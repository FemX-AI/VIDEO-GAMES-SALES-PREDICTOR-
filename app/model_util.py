import joblib
import os

# 1. Get the directory where THIS script is saved
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 2. Build the path to the model relative to this script
# Assuming structure: backend/main.py and models/dec_model.joblib
model_path = os.path.join(BASE_DIR, "..", "models", "model.joblib")
preprocessor_path = os.path.join(BASE_DIR, "..", "models", "prep.joblib")

print(f"Loading model from: {model_path}")
print(f"Loading preprocessor from: {preprocessor_path}")

obj = joblib.load(model_path)
prep = joblib.load(preprocessor_path)
