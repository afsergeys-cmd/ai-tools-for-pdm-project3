# Агент-диспетчер по возвратам

Учебное Flask-приложение с SQLite и интерфейсом для обработки возвратов. Модель Yandex AI Studio готовит рекомендации; итоговое решение остаётся за менеджером. Внешние финансовые операции и отправка сообщений не выполняются.

## Запуск в Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
# Укажите настройки Yandex Cloud в .env
.\.venv\Scripts\python.exe app.py
```

Откройте http://127.0.0.1:5000. Файл `.env` и локальная база SQLite не включаются в Git. До публикации оставшихся материалов pull request остаётся черновиком.
