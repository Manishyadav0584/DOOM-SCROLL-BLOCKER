# backend/train.py

import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import VotingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "dataset.csv")
MODEL_DIR = os.path.join(BASE_DIR, "models")

os.makedirs(MODEL_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)

X = df["text"]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# === NLP ENSEMBLE ===
lr = LogisticRegression(max_iter=2000)
nb = MultinomialNB()
svm = CalibratedClassifierCV(LinearSVC())

ensemble = VotingClassifier(
    estimators=[
        ("lr", lr),
        ("nb", nb),
        ("svm", svm)
    ],
    voting="soft"
)

nlp_pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1,2),
        max_features=50000,
        stop_words="english"
    )),
    ("clf", ensemble)
])

nlp_pipeline.fit(X_train, y_train)

print("NLP Accuracy:", nlp_pipeline.score(X_test, y_test))

joblib.dump(nlp_pipeline, os.path.join(MODEL_DIR, "nlp_ensemble.pkl"))

# === DOOM SCROLL MODEL ===
doom_df = pd.DataFrame({
    "content_risk": [0.1,0.2,0.8,0.9,0.95,0.05],
    "session_duration_sec": [30,60,300,600,900,10],
    "label": [0,0,1,1,1,0]
})

X_doom = doom_df[["content_risk","session_duration_sec"]]
y_doom = doom_df["label"]

rf = RandomForestClassifier()
rf.fit(X_doom, y_doom)

joblib.dump(rf, os.path.join(MODEL_DIR, "doom_model.pkl"))

print("Models trained and saved.")