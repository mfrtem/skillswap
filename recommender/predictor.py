from pathlib import Path
import joblib
import numpy as np

from recommender.features import build_reason, extract_features

MODEL_PATH = Path(__file__).parent / "model.joblib"

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Файл модели не найден: {MODEL_PATH}. Сначала запусти recommender/train.py"
    )

MODEL = joblib.load(MODEL_PATH)

def recommend(profile: dict,candidates: list[dict],limit: int = 10,) -> list[dict]:
    """
    Выполняет запрос от пользователя : ранжирует по скору людей
    :param profile: анкета пользователя, которому ищем пару
    :param candidates: список анкет кандидатов из БД
    :param limit: сколько лучших кандидатов вернуть
    :return: отсортированный список словарей с id, score и reason
    """
    user_id = profile.get("id")
    filtered = [c for c in candidates if c.get("id") != user_id]

    if not filtered:
        return []

    X_list = []
    for candidate in filtered:
        X_list.append(extract_features(profile, candidate))

    probs = MODEL.predict_proba(np.array(X_list))[:, 1]

    results = []
    for candidate, prob in zip(filtered, probs):
        results.append({
            "id": candidate["id"],
            "score": round(float(prob), 4),
            "reason": build_reason(profile, candidate),
        })

    results.sort(key=lambda item: item["score"], reverse=True)
    return results[:limit]


if __name__ == "__main__":
    from recommender.generator import generate_profile

    me = generate_profile(user_id=0)
    others = [generate_profile(user_id=i) for i in range(1, 51)]

    top = recommend(me, others, limit=5)
    print(f"Моя анкета: {me}\n")
    print("Топ-5 рекомендаций:")
    for item in top:
        print(f"  ID {item['id']:2d} | score: {item['score']:.2%} | {item['reason']}")