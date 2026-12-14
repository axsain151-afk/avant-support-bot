# avant-support-bot
Чат-бот техподдержки ООО «АВАНТ» (Курск). Учебный проект, производственная практика, кейс-задача №3.
14 интентов, русский стемминг NLTK Snowball, regex-шаблоны отрицаний, fallback с эскалацией (да/нет).
Развёрнут в Telegram: @avant_support_bot (aiogram 3, long polling).

## Запуск
pip install -r requirements.txt
python provider_bot.py   
# токен в .env: BOT_TOKEN=...

## Тесты
python test_bot.py
# 56 фраз, точность 96.4%, контекст да/нет PASS, 0.007 мс

## Стек
Python 3, NLTK, aiogram 3, python-dotenv.
