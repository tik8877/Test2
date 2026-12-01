# Testing API

Небольшое FastAPI-приложение для лабораторной работы по тестированию и CI.

## Запуск локально

```bash
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

После запуска откройте `http://127.0.0.1:8000`. Интерактивная документация API доступна по адресу `http://127.0.0.1:8000/docs`.

## Запуск тестов

```bash
coverage run --source=main tests.py
coverage report
```

GitHub Actions автоматически устанавливает зависимости и запускает тесты с проверкой покрытия при push и создании pull request.

## Маршруты

| Метод и путь | Результат |
| --- | --- |
| `GET /` | HTML главной страницы |
| `GET /hello` | `201` и приветствие |
| `GET /about` | Информация о сайте |
| `GET /users/{id}` | Пользователь по идентификатору |
| `GET /users?name=Bob&age=30` | Пользователь по параметрам запроса |
| `GET /notfound` | Пример ответа `404` |
