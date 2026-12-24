# Docker и Compose с нуля: как запустить три связанных сервиса

> Перед запуском нескольких сервисов изучите [Docker: основные понятия и команды](DOCKER_ОСНОВЫ_И_CLI.md) и [Dockerfile](DOCKERFILE_ПЕРВЫЙ_ОБРАЗ.md). В этой инструкции мы переходим от **одного контейнера** к нескольким связанным сервисам.

## Зачем это нужно специалисту по безопасности

Когда веб-сайт недоступен, нужно понимать, **что именно запущено, где хранится конфигурация, по какой сети проходят запросы и что останется после перезапуска**. Docker позволяет собирать и запускать приложения в изолированных контейнерах. Контейнер — не отдельная виртуальная машина: он использует ядро операционной системы хоста; Docker Desktop на Windows/macOS обычно запускает Linux-контейнеры через виртуализированное Linux-окружение.

## Пять понятий

| Понятие | Объяснение | В стенде |
|---|---|---|
| Образ (image) | Шаблон для запуска процесса с зависимостями | `nginx:stable-alpine`, `postgres:16-alpine` |
| Контейнер | Запущенный экземпляр образа | `nginx`, `db`, `app` |
| Dockerfile | Описание, как собрать свой образ | `app/Dockerfile` |
| Compose | Один YAML-файл для группы сервисов, сетей, томов | `compose.yaml` |
| Том (volume) | Хранилище, сохраняющее данные между перезапусками | `pgdata` |

## Как читать наш `compose.yaml`

```yaml
services:
  nginx:
    image: nginx:stable-alpine
    ports:
      - "127.0.0.1:8080:80"
    volumes:
      - ./nginx/default.conf:/etc/nginx/conf.d/default.conf:ro
      - ./web/public:/usr/share/nginx/html:ro
```

- `image` — образ; `nginx` запускается **внутри** контейнера, а не из папки с исходниками.
- `ports` — локальный порт 8080 окружения с Docker направляется в порт 80 контейнера.
- `volumes` — подключаем наши файлы конфигурации и HTML **только для чтения** (`ro`).
- Обращение по `/api/...` Nginx передаёт `app:3000` по внутренней сети Docker.

У БД в Compose нет опубликованного порта — это уменьшает лишнюю поверхность доступа. Подключаться к ней можно из контейнеров Docker или через `docker compose exec db ...`.

## В чём разница между `up`, `start`, `stop`, `down`

```bash
docker compose up -d --build  # собрать/создать/запустить сервисы в фоне
docker compose ps            # посмотреть состояние контейнеров
docker compose logs nginx    # посмотреть журналы Nginx
docker compose stop          # остановить, не удаляя контейнеры
docker compose start         # запустить существующие контейнеры
docker compose down          # остановить и удалить контейнеры и сеть, но сохранить именованный том
```

**Не выполняйте** `docker compose down -v`, если хотите сохранить PostgreSQL: `-v` удаляет том с данными. Для первого знакомства полезно сравнить `stop/start` и `down/up`, но не трогать том БД.

## Проверка готовности перед лабораторной работой

В терминале Codespaces (или локального Docker) из корня проекта:

```bash
docker version
docker compose version
python3 scripts/verify_structure.py
```

Если Docker установлен, но сервер недоступен, `docker version` выведет ошибку подключения к daemon — это не ошибка YAML.

Выберите личный вариант **один раз**:

```bash
python3 scripts/select_variant.py 3.5
```

Вместо `3.5` подставьте свой. Скрипт отказывается переписывать существующий `.env`, чтобы не перепутать данные.

Запуск:

```bash
docker compose config             # проверить итоговую конфигурацию
docker compose up -d --build
docker compose ps
docker compose exec nginx nginx -t
curl -i http://127.0.0.1:8080/
curl -i http://127.0.0.1:8080/api/health
```

`compose config` проверяет синтаксис и подстановки переменных, а не работоспособность программы. `nginx -t` проверяет синтаксис Nginx, а HTTP-запрос — **действительную** доступность сервиса.

## Журналы и диагностика

```bash
docker compose logs --tail 60 nginx
docker compose logs --tail 60 app
docker compose logs --tail 60 db
docker compose ps -a
```

Не путайте **запущенный контейнер** с **работающим приложением**. Например, `db` может быть запущен, но API всё равно возвращает ошибку, если неверные параметры соединения.

## Опциональный SFTP

В Compose есть сервис `sftp`, но он **не запускается** при обычном `docker compose up`. Нужен профиль:

```bash
docker compose --profile sftp-demo up -d --build sftp
```

См. [подробную лабораторию SSH/SFTP и FileZilla](SSH_SFTP_FILEZILLA.md). В S1-02 он не обязателен.

## Основные ошибки новичка

- `Cannot connect to the Docker daemon`: проверить, работает ли Docker Desktop/daemon.
- `port is already allocated`: проверить, занят ли **порт 8080** на окружении с Docker; не запускать второй такой же сервис на том же IP и порту.
- `no configuration file provided`: вы не в корне проекта с `compose.yaml`.
- `db is unhealthy`: посмотреть `docker compose logs db`; не удалять том без диагностики.
- `curl: (7) Failed to connect`: проверка портов, контейнеров, forwarding, а не автоматическое изменение HTML.
- `permission denied`: проверить права Docker и местоположение проекта; не решать всё командой `chmod -R 777`.

## Практическое мини-задание

1. Найти в `compose.yaml` три главных сервиса, их образы/сборку и сети.
2. Предсказать, какие сервисы имеют опубликованные порты, проверить по `docker compose ps`.
3. Выполнить `docker compose logs nginx`, открыть сайт и найти запись нового запроса.
4. Объяснить, почему `web/public/index.html` — файл, а не веб-сервер.
5. Указать, какие данные пропадут при `down`, а какие сохранятся благодаря `pgdata`.

Официальная документация: [Docker Compose](https://docs.docker.com/compose/) · [Обзор установки](https://docs.docker.com/compose/install/).

**Подробнее:** [Переменные окружения и личный вариант](ПЕРЕМЕННЫЕ_ОКРУЖЕНИЯ.md).
