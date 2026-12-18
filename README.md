<h1 align="center">Hi there, it's <a href="https://github.com/mfrtem" target="_blank">Afina</a> & <a href="https://github.com/IvanGapon" target="_blank">Ivan</a></h1>
<h3 align="center">SkillSwap - telegram-бот для поиска напарников по обмену навыками с ML-рекомендациями</h3>

Наша лабораторная работа заключалась в реализации telegram бота для поиска партнеров по обучению. Пользователь заходит в бота, заполняет анкету, а модель ранжирует кандидатов из базы и подбирает наиболее подходящих напарников.
Ознакомиться с ботом можно в телеграме : `@SkillSwapStudyBot`

<h3 align="center">Структура проекта</h3>

- **`bot/`** — исходный код Telegram-бота:
  - [`main.py`](https://github.com/mfrtem/skillswap/blob/main/bot/main.py) — точка входа и запуск бота.
  - [`config.py`](https://github.com/mfrtem/skillswap/blob/main/bot/config.py) — загрузка настроек и токена.
  - [`database.py`](https://github.com/mfrtem/skillswap/blob/main/bot/database.py) — работа с базой данных анкет.
  - [`states.py`](https://github.com/mfrtem/skillswap/blob/main/bot/states.py) — сценарии заполнения анкеты.
  - [`keyboards.py`](https://github.com/mfrtem/skillswap/blob/main/bot/keyboards.py) — клавиатуры и кнопки интерфейса.
  - [`skill_catalog.py`](https://github.com/mfrtem/skillswap/blob/main/bot/skill_catalog.py) — каталог доступных навыков.
  - [`handlers/`](https://github.com/mfrtem/skillswap/tree/main/bot/handlers) — обработчики сообщений:
    - [`commands.py`](https://github.com/mfrtem/skillswap/blob/main/bot/handlers/commands.py) — базовые команды бота.
    - [`registration.py`](https://github.com/mfrtem/skillswap/blob/main/bot/handlers/registration.py) — регистрация и редактирование анкеты.
    - [`recommendations.py`](https://github.com/mfrtem/skillswap/blob/main/bot/handlers/recommendations.py) — выдача рекомендаций с использованием `recommender`.
- **`recommender/`** — модуль ML-рекомендаций:
  - [`features.py`](https://github.com/mfrtem/skillswap/blob/main/recommender/features.py) — извлечение 9 признаков
  - [`generator.py`](https://github.com/mfrtem/skillswap/blob/main/recommender/generator.py) — генератор синтетических анкет и датасета для первичного обучения.
  - [`train.py`](https://github.com/mfrtem/skillswap/blob/main/recommender/train.py) — обучение `LogisticRegression` и сохранение модели.
  - [`model.joblib`](https://github.com/mfrtem/skillswap/blob/main/recommender/model.joblib) — сохранённая обученная модель.
  - [`predictor.py`](https://github.com/mfrtem/skillswap/blob/main/recommender/predictor.py) — функция `recommend(profile, candidates, limit)` для ранжирования кандидатов.
- [`pyproject.toml`](https://github.com/mfrtem/skillswap/blob/main/pyproject.toml) и [`uv.lock`](https://github.com/mfrtem/skillswap/blob/main/uv.lock) — конфигурация зависимостей и окружения.
- [`seed.py`](https://github.com/mfrtem/skillswap/blob/main/seed.py) — скрипт для наполнения БД тестовыми анкетами 

<h3 align="center">Как запустить</h3>

Проект запускается через менеджер зависимостей `uv`.

1. Клонировать репозиторий и установить зависимости:
```bash
git clone https://github.com/mfrtem/skillswap.git
cd skillswap
uv sync