# Разграничение доступа PostgreSQL

**S2-02:** научиться администрировать доступ к существующим данным. Вы уже умеете писать SQL; теперь важно понимать, от имени кого выполняется запрос и почему СУБД разрешает или запрещает его. Теория и тренажёр: `pm01-course-materials/sprint-02/06-postgresql.md` и `trainers/postgresql.html`. Здесь — маршрут по своему стенду.

## 1. Где работаем

В личном Codespace используем действующий Docker-сервис `db` (PostgreSQL 16), базу `labdb`, административную роль `labuser`. Устанавливать локальную PostgreSQL, открывать порт 5432, менять пароль, `public.tickets` или удалять том не требуется. Рабочий API должен быть готов по S1-03.

```bash
docker compose ps
curl -i http://127.0.0.1:8080/api/health
docker compose exec -T app printenv UNIT_CODE
python3 sprint-02/scripts/prepare-db.py
```

Последняя команда выбирает SQL-файл по коду из работающего приложения, создаёт только вашу учебную схему и две синтетические записи (если их ещё нет), затем проверяет код. Сверьте сообщение `Готово: ...` с карточкой. При ошибке остановитесь, не запускайте все SQL-файлы вручную и не пересоздавайте том.

## Структура БД компаний

```text
PostgreSQL (контейнер db)
└── labdb
    ├── public.tickets        ← рабочие заявки первого спринта; не меняем
    └── учебная схема вашей компании
        └── одна таблица       ← объект настройки S2-02
```

| Компания | Схема и таблица | Назначение |
|---|---|---|
| TechStore | `s2_ts.inventory` | Учёт товаров |
| LogiTrans | `s2_lt.shipments` | Учёт отправлений |
| ServicePro | `s2_sp.work_orders` | Учёт работ |

В личной базе создаётся только одна из этих схем. Все три таблицы имеют пять полей; внешних ключей и последовательностей нет. Структура:

| Поле | Тип и ограничения | Смысл |
|---|---|---|
| `id` | integer, PRIMARY KEY | Уникальный идентификатор; указываем явно |
| `unit_code` | text, NOT NULL | Код своего подразделения |
| `sku` / `tracking` / `equipment` | text, NOT NULL | Артикул / номер груза / оборудование |
| `product` / `destination` / `work_type` | text, NOT NULL | Название товара / пункт доставки / тип работы |
| `status` | text, NOT NULL, DEFAULT 'open', CHECK open/closed | Состояние записи |

Имена полей в строках с `/` относятся к TechStore, LogiTrans и ServicePro соответственно. Используйте только свою пару. `unit_code` не ограничивает права на строки сам по себе. RLS в S2-02 не требуется.

## 2. Подключение и осмотр

Команда в терминале Linux:

```bash
docker compose exec db psql -U labuser -d labdb
```

Далее команды в `psql` (не в Bash):

```sql
SELECT current_database(), session_user, current_user;
```

```text
\conninfo
\du
\dn
```

SQL заканчивается `;`; команды клиента `psql` начинаются с `\` и выполняются без `;`. `\dt s2_ts.*`, `\d s2_ts.inventory`, `\dp s2_ts.inventory` — примеры для TechStore: замените имя схемы и таблицы своим из таблицы выше. `\q` возвращает в Bash. Убедитесь, что увидели свою таблицу и данные через SELECT. Администратор `labuser` в учебной конфигурации не подходит для доказательства отказа — у него суперправа.

## 3. Что такое политика доступа

Роль существует на уровне кластера, а разрешения выдаются на конкретные объекты. Роли `s2_reader` и `s2_editor` — наборы полномочий без LOGIN и суперправ, а не отдельные пароли. В этой задаче переключаемся между ними с SET ROLE; это проверка авторизации, не вход по сети.

| Право | s2_reader | s2_editor |
|---|---|---|
| USAGE на свою схему | да | да |
| SELECT на свою таблицу | да | да |
| INSERT | нет | да |
| UPDATE | нет | да |
| DELETE | нет | нет |

```mermaid
flowchart TD
    A[Сеанс labuser] -->|SET ROLE| R[s2_reader]
    A -->|SET ROLE| E[s2_editor]
    R -->|USAGE схемы| T[Таблица своей компании]
    E -->|USAGE схемы| T
    R -->|SELECT| Read[Чтение]
    E -->|SELECT INSERT UPDATE| Write[Чтение и изменение]
    R -.-> D[DELETE не разрешён]
    E -.-> D
```

Схема показывает переключение проверяемого субъекта и ожидаемые полномочия, а не членство в ролях.

USAGE позволяет обратиться к имени таблицы в схеме, но не разрешает читать данные; для этого нужен отдельный SELECT. Права выдают через GRANT и отзывают через REVOKE. В PostgreSQL отказ означает отсутствие эффективного разрешения, а не отдельный запрет DENY. Не выдавайте `GRANT ALL` и не расширяйте права `PUBLIC`. Связь с S2-01: как и с файловыми правами, проверяйте от имени конкретного субъекта, а не root/администратора.

## Независимый пример: выдача и отзыв прав

Это тренировка, не решение S2-02. Используем отдельные имена `pm01_demo`, `pm01_demo_reader`, `pm01_demo_editor`. Запускайте только в личной учебной БД под `labuser`, по одному блоку в интерактивном `psql`. Если такие роли или схема уже существуют, остановитесь и согласуйте другое имя; ничего не удаляйте. Проверка перед началом:

```sql
SELECT nspname FROM pg_namespace WHERE nspname = 'pm01_demo';
SELECT rolname FROM pg_roles WHERE rolname IN ('pm01_demo_reader','pm01_demo_editor');
```

Ожидается 0 строк в обоих запросах. Вся демонстрация находится в одной транзакции, которая в конце откатывается. Если потеряете контекст или получите непредвиденную ошибку, выполните `ROLLBACK;` и начните заново после проверки. Не выполняйте `COMMIT` в этом примере.

### 1. Создание объектов и ролей

```sql
BEGIN;
CREATE SCHEMA pm01_demo;
CREATE TABLE pm01_demo.notes (id integer PRIMARY KEY, title text NOT NULL);
INSERT INTO pm01_demo.notes VALUES (1, 'Учебная запись');
CREATE ROLE pm01_demo_reader NOLOGIN;
CREATE ROLE pm01_demo_editor NOLOGIN;
ALTER ROLE pm01_demo_editor NOSUPERUSER NOCREATEDB NOCREATEROLE NOLOGIN;
SELECT rolname, rolcanlogin, rolsuper, rolcreatedb, rolcreaterole
FROM pg_roles WHERE rolname IN ('pm01_demo_reader','pm01_demo_editor');
```

`CREATE ROLE` создаёт субъект, `ALTER ROLE` меняет его свойства. В примере `ALTER ROLE` явно закрепляет безопасные атрибуты редактора; это не выдача прав таблицы. `NOLOGIN` не позволяет начать сеанс непосредственно этой ролью. Пароли здесь не нужны.

### 2. Схема и таблица — разные уровни

```sql
GRANT USAGE ON SCHEMA pm01_demo TO pm01_demo_reader, pm01_demo_editor;
GRANT SELECT ON pm01_demo.notes TO pm01_demo_reader;
GRANT SELECT, INSERT ON pm01_demo.notes TO pm01_demo_editor;
```

Читатель может читать; редактор пока может читать и добавлять. Право UPDATE намеренно ещё не выдано. `USAGE` позволяет обратиться к объекту схемы, но не даёт права читать таблицу сам по себе.

### 3. Проверка от другого субъекта

```sql
SET ROLE pm01_demo_reader;
SELECT session_user, current_user;
SELECT * FROM pm01_demo.notes;
SAVEPOINT before_denied_insert;
INSERT INTO pm01_demo.notes VALUES (2, 'Проверка отказа');
```

Ожидается `permission denied for table notes`. Это нормальный ожидаемый результат. Транзакция после ошибки не принимает следующие SQL-команды до отката. Введите:

```sql
ROLLBACK TO SAVEPOINT before_denied_insert;
RESET ROLE;
SET ROLE pm01_demo_editor;
INSERT INTO pm01_demo.notes VALUES (2, 'Учебная запись редактора');
SELECT * FROM pm01_demo.notes;
RESET ROLE;
```

Теперь INSERT прошёл. В `session_user` остаётся исходная роль подключения, `current_user` меняется. Не проверяйте запрет только под администратором: он может обойти обычные права.

### 4. Изменяем политику и проверяем результат

```sql
GRANT UPDATE ON pm01_demo.notes TO pm01_demo_editor;
SELECT has_table_privilege('pm01_demo_editor','pm01_demo.notes','UPDATE');
REVOKE UPDATE ON pm01_demo.notes FROM pm01_demo_editor;
SELECT has_table_privilege('pm01_demo_editor','pm01_demo.notes','UPDATE');
```

Ожидается `t`, затем `f`. Отзыв конкретного разрешения не обязательно устраняет доступ, полученный через другие роли или `PUBLIC`. В этом изолированном примере других источников права нет.

В конце демонстрации:

```sql
ROLLBACK;
SELECT nspname FROM pg_namespace WHERE nspname = 'pm01_demo';
SELECT rolname FROM pg_roles WHERE rolname IN ('pm01_demo_reader','pm01_demo_editor');
```

Ожидается 0 строк: и демонстрационные объекты, и роли, и данные откатились. В индивидуальной S2-02 итоговые права, напротив, должны остаться в БД; откатываются только тестовые изменения данных.

## 4. Самостоятельная настройка своей компании

Демонстрационные объекты уже откатили. Теперь выполните условия [S2-02](../tasks/S2-02.md): создайте `s2_reader` и `s2_editor`, если их нет, выдайте USAGE на свою схему и ровно те права таблицы, которые указаны в матрице. Используйте полные имена `схема.таблица`. Не меняйте `labuser`, объекты `public` и права других ролей. Если имена уже заняты, проверьте атрибуты и членство через `\du`, `\drg` (если доступно в клиенте), `pg_roles`; не удаляйте роли и не расширяйте полномочия вслепую. При неожиданных правах согласуйте исправление с преподавателем.

Проверка атрибутов:

```sql
SELECT rolname, rolcanlogin, rolsuper, rolcreatedb, rolcreaterole
FROM pg_roles WHERE rolname IN ('s2_reader','s2_editor');
```

Для сохранения собственного `roles.sql` используйте условное создание роли. Пример только для независимого имени (не готовое решение):

```sql
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'example_group') THEN
        CREATE ROLE example_group NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
    END IF;
END $$;
```

Это иллюстрация синтаксиса, выполнять её не обязательно. Условие предотвращает ошибку повторного CREATE ROLE, но не исправляет автоматически существующие атрибуты и лишние права. В своём файле предусмотрите проверку, осознанное назначение точных прав, при необходимости отзыв лишних прямых разрешений на свои объекты. Не используйте глобальный REVOKE или DROP. Файл описывает итоговую настройку, без тестовых INSERT/UPDATE/DELETE и без намеренно ошибочных запросов. При повторном запуске он не должен расширять права.

## 5. Проверка результата

Сначала проверьте эффективные права. Ниже диагностический шаблон: вместо `SCHEMA` и `SCHEMA.TABLE` подставьте реальные имена в одинарных кавычках (например, `'s2_lt'` и `'s2_lt.shipments'`). Это запросы проверки, не выдачи прав.

```sql
SELECT role_name, has_schema_privilege(role_name, 'SCHEMA', 'USAGE') AS usage_ok
FROM (VALUES ('s2_reader'),('s2_editor')) r(role_name);
SELECT role_name, action,
       has_table_privilege(role_name, 'SCHEMA.TABLE', action) AS allowed
FROM (VALUES ('s2_reader'),('s2_editor')) r(role_name)
CROSS JOIN (VALUES ('SELECT'),('INSERT'),('UPDATE'),('DELETE')) a(action);
```

Сопоставьте фактическую таблицу с ожидаемой матрицей. Затем подтвердите её реальными операциями. Для записи выберите свободный `id` (например, 99 после проверки), свой `unit_code`, два обязательных текстовых поля и допустимый status. Вставка с повторным id или нарушенным CHECK не доказывает отказ по правам.

- Читатель: `SET ROLE s2_reader;` → чтение своей таблицы → `RESET ROLE;`.
- Отдельная транзакция для каждой ожидаемо запрещённой операции: `BEGIN; SET LOCAL ROLE s2_reader;` → ваш корректный INSERT или UPDATE или DELETE тестовой записи → `ROLLBACK;`. После ошибки обязательно откатитесь, прежде чем начинать следующую проверку. Для DELETE используйте проверяемую строку; даже если неожиданно разрешён, ROLLBACK вернёт данные. Не удаляйте реальные данные вне транзакции.
- Редактор: `BEGIN; SET LOCAL ROLE s2_editor;` → INSERT тестовой строки → UPDATE этой же строки → SELECT результата → `ROLLBACK;`. DELETE проверьте отдельно по той же безопасной схеме; он должен быть запрещён.

`SET LOCAL ROLE` действует до конца транзакции; если использовали обычный `SET ROLE`, возвращайтесь через `RESET ROLE;`. При ошибке `current transaction is aborted` сначала ROLLBACK. Запишите фактические ответы в `db.md`, а не заранее придуманный вывод.

| Симптом | Что проверить |
|---|---|
| relation does not exist | База, схема, полное имя, выполнена ли подготовка |
| permission denied for schema | USAGE схемы и текущая роль |
| permission denied for table | Право на конкретную операцию, текущая роль |
| duplicate key / NOT NULL / CHECK | Корректность тестовых данных; это не отказ ACL |
| неожиданно разрешено | Владелец, SUPERUSER, членство, PUBLIC, эффективные права |
| current transaction is aborted | ROLLBACK; затем новая проверка |

## 6. Сохранение и воспроизведение

Выйдите из `psql` (`\q`). Из корня стенда создайте/откройте свой `work/sprint-02/ВАШ-КОД/roles.sql` и `db.md`. Для повторного запуска сохранённого файла из Bash (замените ВАШ-КОД):

```bash
docker compose exec -T db psql -X -v ON_ERROR_STOP=1 -U labuser -d labdb < work/sprint-02/ВАШ-КОД/roles.sql
curl -i http://127.0.0.1:8080/api/health
```

`-T` отключает псевдотерминал для чтения файла, `-X` исключает локальные настройки psql, `ON_ERROR_STOP=1` останавливает пакет при ошибке; `<` подаёт содержимое файла в stdin. Проверьте матрицу после повторного запуска. Если команда завершилась ошибкой, разберите её, не удаляйте БД. Не помещайте секреты и реальные данные в Git. Оставьте итоговую политику в базе; тестовые данные откатите. Файл нужен для воспроизведения в отдельной среде в дальнейшей практике.

Сдайте только результаты из [условий S2-02](../tasks/S2-02.md). Демонстрация и тренажёр — помощь, отдельно не оцениваются. Ссылка на теорию: [документация PostgreSQL 16](https://www.postgresql.org/docs/16/user-manag.html).

## Оформление и самопроверка

Используйте [шаблон db.md](../templates/REPORT.md#s2-02--dbmd). В таблице ожидаемых прав укажите собственную схему. Для факта сохраните результаты `SET ROLE`, успешных и отклонённых запросов. Чтобы не принять нарушение ограничения данных за отказ доступа, используйте корректные значения своей таблицы, например свободный `id=99` и свой `unit_code`. После ожидаемого отказа в транзакции выполните `ROLLBACK` (или `ROLLBACK TO SAVEPOINT`, если создавали точку сохранения). `RESET ROLE` возвращает административную роль; не выполняйте проверку прав под ней. Результат `has_table_privilege` полезен для сверки, но не заменяет требуемые фактические запросы. Не изменяйте рабочую таблицу `public.tickets`.
