## Небольшая инструкция для быстрого понимания сего творения:
### Я сам всё протестил, и вроде всё работает.

| Задание | Метод | URL | Что вводить |
|---------|-------|-----|-------------|
| **Отправка письма** | `POST` | `/api/messages/send/` | JSON: `{"sender": "sudent@urfu.ru", "receiver": "teacher@urfu.ru", "title": "тема", "content": "текст"}` |
| **Входящие** | `GET` | `/api/messages/` | — |
| **Исходящие** | `GET` | `/api/messages/?view=outbox` | — |
| **Просмотр + отметка** | `GET` | `/api/messages/<id>/` | — |
| **Перемещение** | `PATCH` | `/api/messages/<id>/` | JSON: `{"folder": ("archive" \ или "trash" \ или "outbox"}` |
| **Удаление** | `DELETE` | `/api/messages/<id>/` | — |