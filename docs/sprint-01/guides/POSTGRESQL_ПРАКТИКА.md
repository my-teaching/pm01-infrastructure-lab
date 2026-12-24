# PostgreSQL в учебном стенде: таблицы, запросы, проверки и типичные ошибки

## Зачем это специалисту по безопасности

В базе данных могут храниться заявки, служебные сведения и журналы. Нужно понимать не только команды SQL, но и **что хранится, кто имеет доступ, где живут данные, как проверить результат и почему опасна потеря тома**.

Мы работаем **только со своей учебной PostgreSQL**, внутри Docker. Для S1-01 и начала S1-02 запускать базу специально не требуется. Эта лаборатория относится прежде всего к S1-03.

## 1. Где база и как с ней связаться

- Образ: `postgres:16-alpine`.
- Сервис в Compose: `db`.
- Внутренний порт: `5432`; снаружи он **не опубликован**.
- База: `labdb`, пользователь: `labuser`.
- Таблица: `tickets`, определена в `database/001_schema.sql`.
- Данные живут в именованном томе `pgdata`, а не просто в папке проекта.

Из корня личного репозитория:

```bash
docker compose up -d --build
docker compose ps
docker compose exec db psql -U labuser -d labdb
```

После подключения появится приглашение `labdb=>`. Здесь вы вводите **SQL или метакоманды psql**, не команды Linux. Чтобы выйти: `\q`.

## 2. Как посмотреть структуру

Внутри `psql`:

```sql
\dt
\d tickets
SELECT current_database(), current_user;
SELECT count(*) FROM tickets;
```

Или одной командой из терминала:

```bash
docker compose exec db psql -U labuser -d labdb -c 'SELECT count(*) FROM tickets;'
```

Главные столбцы таблицы `tickets`:

| Поле | Смысл |
|---|---|
| `id` | Числовой первичный ключ заявки |
| `company`, `variant`, `unit_code` | Принадлежность учебному подразделению |
| `title` | Текст проблемы |
| `category` | Категория, например «Оборудование» |
| `priority` | `low`, `normal`, `high` |
| `status` | `open`, `in_progress`, `resolved` |
| `created_at` | Время создания |

## 3. Загрузка синтетических данных

Сначала убедитесь, что `.env` соответствует вашему варианту, например через `GET /api/info`. Затем **один раз**:

```bash
bash scripts/import_seed.sh
```

Скрипт выбирает SQL-файл `database/seeds/КОД.sql` по `UNIT_CODE` из `.env`. Например, `SP-35.sql`. В учебных данных предусмотрена проверка существования похожих начальных записей; это не промышленная миграция, и не нужно произвольно менять SQL-файл.

## 4. Базовые SELECT-запросы

```sql
SELECT id, title, status FROM tickets ORDER BY id DESC LIMIT 10;
SELECT id, title, priority FROM tickets WHERE unit_code='SP-35' ORDER BY id;
SELECT status, count(*) FROM tickets GROUP BY status ORDER BY status;
SELECT id, title FROM tickets WHERE title ILIKE '%сеть%';
```

**Для своего варианта** замените код `SP-35`. Обратите внимание: `ILIKE` нечувствителен к регистру, `WHERE` фильтрует, `ORDER BY` упорядочивает, `LIMIT` ограничивает число строк.

### Почему нужно фильтровать по варианту

В стенде каждая личная база обычно изолирована своим Codespace, а API дополнительно фильтрует по компании и варианту. Но это **учебная изоляция**, а не полноценная система авторизации. На второй неделе отдельно рассмотрим роли и права.

## 5. Как CREATE и PATCH связаны с SQL

Когда клиент отправляет `POST /api/tickets`, Node.js выполняет параметризованный `INSERT ... RETURNING *`. Когда отправляется `PATCH /api/tickets/ID/status`, приложение выполняет `UPDATE` с проверкой `company` и `variant`.

Проверка после API-вызова:

```bash
docker compose exec db psql -U labuser -d labdb -c 'SELECT id,company,variant,unit_code,title,status FROM tickets ORDER BY id DESC LIMIT 5;'
```

Важно понимать: **JSON-запрос клиента не является SQL-запросом**. Клиент говорит с Node.js по HTTP, а Node.js — с PostgreSQL по SQL.

## 6. Безопасная учебная тренировка UPDATE через транзакцию

В `psql` можно посмотреть действие изменения, **не сохраняя его**, если завершить транзакцию `ROLLBACK`:

```sql
BEGIN;
SELECT id, title, status FROM tickets WHERE unit_code='SP-35' ORDER BY id LIMIT 2;
UPDATE tickets SET status='in_progress'
 WHERE id=12345 AND unit_code='SP-35';
SELECT id, status FROM tickets WHERE id=12345;
ROLLBACK;
```

`12345` — **пример, замените на реальный ID из SELECT**, иначе будет обновлено 0 строк. Не делайте `UPDATE tickets SET ...` без `WHERE`: это изменит все записи. Для основной работы S1-03 состояние заявки лучше менять через REST API, а SQL использовать для подтверждения результата.

## 7. PostgreSQL-ограничения

В схеме есть ограничения `NOT NULL` и `CHECK`. Например, `priority` допускает только `low`, `normal`, `high`, а `status` — `open`, `in_progress`, `resolved`. Они защищают согласованность данных, но **не заменяют** проверку пользователей и защищённые соединения.

Приложение использует **параметризованные SQL-запросы** (`$1`, `$2` и т. д.), что помогает избежать простого построения SQL из пользовательского текста.

## 8. Журналы, тома и данные

```bash
docker compose logs --tail 60 db
docker compose exec db pg_isready -U labuser -d labdb
docker volume ls
```

- `docker compose restart db` перезапускает сервис, но не удаляет данные тома.
- `docker compose down` удаляет контейнеры, но **оставляет** именованный том.
- `docker compose down -v` **удалит** и том. На лабораторных работах так делать нельзя без согласования.
- Изменение `database/001_schema.sql` после первой инициализации PostgreSQL **не обновляет** автоматически существующую таблицу. Для следующих спринтов нужны явные SQL-миграции.

## 9. Упражнения

1. Найдите свою компанию и вариант через `GET /api/info`.
2. Загрузите демонстрационные данные и получите количество записей.
3. Создайте одну заявку через API, получите ID.
4. Найдите её в PostgreSQL через SELECT и объясните значения `id`, `unit_code`, `status`.
5. Для дополнительной практики измените статус через PATCH, затем повторите SQL SELECT.
6. Назовите три меры, которые нельзя выполнять в реальной базе без проверки: удаление тома, массовый UPDATE без WHERE, публикация порта с паролем.

Официальная документация: [PostgreSQL Tutorial](https://www.postgresql.org/docs/current/tutorial.html) · [`psql`](https://www.postgresql.org/docs/current/app-psql.html).
