# S2-02 Отчет по PostgreSQL (Вариант 2.4, LT-24)

## 1. Объект
- **Схема:** s2_lt
- **Таблица:** s2_lt.shipments
- **Поля:** tracking, destination, unit_code
- **Тестовая строка:** tracking='LT-24', destination='Склад №4', unit_code='LT-24'

## 2. Матрица привилегий
| Роль | SELECT | INSERT | UPDATE | DELETE |
| :--- | :--- | :--- | :--- | :--- |
| s2_reader | Разрешено | Запрещено | Запрещено | Запрещено |
| s2_editor | Разрешено | Разрешено | Разрешено | Запрещено |

## 3. Фактические проверки (через SET ROLE)
- s2_reader: SELECT работает, INSERT -> permission denied
- s2_editor: INSERT/UPDATE работают, DELETE -> permission denied
- Все тестовые изменения отменены через ROLLBACK.

## 4. API health
- curl -i http://127.0.0.1:8080/api/health -> HTTP 200 OK
- Ответ: {"status":"ok","database":"connected","service":"pm01-tickets"}
