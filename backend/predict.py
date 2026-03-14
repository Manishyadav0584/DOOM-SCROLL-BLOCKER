import os
import joblib

nlp_model = None


def load_model():
    global nlp_model

    if nlp_model is None:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        MODEL_PATH = os.path.join(BASE_DIR, "models", "nlp_ensemble.pkl")
        nlp_model = joblib.load(MODEL_PATH)

    return nlp_model


def get_risk_score(features: dict):

    model = load_model()
    text = features.get("page_text", "")

    # Short content = likely meme
    if len(text.strip()) < 40:
        return 0.9

    prob_educational = model.predict_proba([text])[0][1]

    # STRICT MODE
    if prob_educational >= 0.8:
        return 0.1   # safe
    else:
        return 0.9   # block