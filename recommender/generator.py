import random
import numpy as np

from recommender.features import extract_features

SEED = 42
rng = random.Random(SEED)

SKILLS_POOL = ["Python", "SQL", "English", "Math", "C++",
    "ML", "Design", "Guitar", "German", "Excel"]
FORMATS = ["online", "offline", "any"]
SEXES = ["M", "F"]
PREF_SEXES = ["M", "F", "any"]
GAPS = [-1, 0, 2, 5, 10]

def random_skills() -> list[tuple[str, int]]:
    """
    войд функция которая гененирует случайным образом для нас список навыков ( желаний ) с приоритетами
    :return: список навыков ( желаний ) с приоритетами
    """
    k = rng.randint(1, 3)
    chosen = rng.sample(SKILLS_POOL, k)
    return [(skill, rng.randint(1, 3)) for skill in chosen]

def generate_profile(user_id: int) -> dict:
    """
    создает случайного пользователя для заданного идентефикатора ПК
    :param user_id: айди который будет у пользователя
    :return: полный список характеристик пользователя
    """
    return {
        "id": user_id,
        "wants_to_learn": random_skills(),
        "can_teach": random_skills(),
        "sex": rng.choice(SEXES),
        "preferred_sex": rng.choice(PREF_SEXES),
        "age": rng.randint(18, 35),
        "gap": rng.choice(GAPS),
        "format": rng.choice(FORMATS),
    }


def generate_dataset(n_users: int = 300, n_pairs: int = 6000,seed: int = SEED) -> tuple[np.ndarray, np.ndarray]:
    """
    Генератор для выборки для обучения
    :param n_users: количество юзеров
    :param n_pairs: сколько пар ( в частности количество строк в тренировочной выборке )
    :param seed: сид если потребуется сделать другую выборку
    :return: выводит 2 списка: трейн и результаты
    """
    rng.seed(seed)
    users = [generate_profile(i) for i in range(n_users)]

    weights = np.array([0.25, 0.18, 0.1, 0.12, 0.09, 0.04, 0.09, 0.04, 0.09])
    # FEATURE_NAMES = [
    #     "direct_skill_score",
    #     "reverse_skill_score",
    #     "buddy_skill_score",
    #     "has_top1_match",
    #     "sex_match",
    #     "reverse_sex_match",
    #     "direct_age_score",
    #     "reverse_age_score",
    #     "format_match",
    # ]
    threshold = 0.4
    noise_std = 0.1

    X_list = []
    y_list = []

    for _ in range(n_pairs):
        p, c = rng.sample(users, 2)
        feats = extract_features(p, c)

        score = float(np.dot(weights, feats))
        noisy_score = score + rng.gauss(0.0, noise_std)
        label = int(noisy_score > threshold)

        X_list.append(feats)
        y_list.append(label)

    return np.array(X_list), np.array(y_list)


if __name__ == "__main__":
    X, y = generate_dataset()
    print(f"X shape: {X.shape}, y shape: {y.shape}")
    print(f"Доля лайков y = 1 : {y.mean():.2%}")

