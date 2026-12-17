from pathlib import Path
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split

from recommender.features import FEATURE_NAMES
from recommender.generator import generate_dataset

SEED = 42
MODEL_PATH = Path(__file__).parent / "model.joblib"

def train_model() -> None:
    X, y = generate_dataset()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=SEED, stratify=y)

    model = LogisticRegression(random_state=SEED)
    model.fit(X_train, y_train)

    y_proba = model.predict_proba(X_test)[:, 1]
    y_pred = model.predict(X_test)

    print(f"ROC-AUC:  {roc_auc_score(y_test, y_proba):.4f}")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")

    joblib.dump(model, MODEL_PATH)
    print(f"Модель сохранена в: {MODEL_PATH}")

if __name__ == "__main__":
    train_model()