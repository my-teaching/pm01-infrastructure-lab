# Спринт 01 · Развёртывание инфраструктуры

[Все спринты](../README.md) · [Главная страница стенда](../../README.md)

Первый спринт учит **работать с Linux и Git, запускать веб-сервер, понимать HTTP и проверять REST API и PostgreSQL**. Задания выполняются в порядке S1-01 → S1-02 → S1-03. Инцидент выдаётся отдельно, после изучения необходимых инструментов.

## Задания

| Задание | Что открыть и сделать | Что сдаём |
|---|---|---|
| [S1-01 · Рабочее Linux-окружение, Git и удалённый доступ](tasks/S1-01.md) | Подготовьте Linux, Git и Codespace. Docker пока не нужен. | Ссылки на репозиторий, README и коммит, вывод команд по карточке |
| [S1-02 · Nginx, HTTP и диагностика веб-сервера](tasks/S1-02.md) | Откройте свою страницу через Nginx и найдите запрос в журнале. | Коммит с HTML, адрес, HTTP 200, DevTools и строка журнала |
| [S1-03 · Docker Compose, приложение, PostgreSQL и API](tasks/S1-03.md) | Сопоставьте ответы API и запись PostgreSQL. PATCH изучается дополнительно. | Коммит, состояние служб, health, GET, POST и SQL по тому же ID |
| [INC-01 · веб-сервис недоступен (403)](https://github.com/my-teaching/pm01-infrastructure-lab/blob/sprint-01/incident-01/docs/sprint-01/INC-01/INC-01.md) | После S1-03 подтвердите причину отказа и повторите проверку страницы. | Общий отчёт и личное доказательство по роли |

## Подробные инструкции

| Тема | Файл |
|---|---|
| Как компоненты соединены | [Карта архитектуры](guides/КАРТА_АРХИТЕКТУРЫ.md) |
| Docker: самое начало | [Контейнеризация, Docker Hub, pull/run/exec/stop, Docker CLI](guides/DOCKER_ОСНОВЫ_И_CLI.md) |
| Свой первый Dockerfile | [FROM, WORKDIR, COPY, RUN, CMD и ENTRYPOINT](guides/DOCKERFILE_ПЕРВЫЙ_ОБРАЗ.md) и [пример](examples/dockerfile-hello/) |
| Список команд Docker | [Шпаргалка CLI](guides/DOCKER_ШПАРГАЛКА.md) |
| После знакомства с образами | [Docker Compose и запуск стенда](guides/DOCKER_COMPOSE_С_НУЛЯ.md) |
| Сети Docker, Bridge, NAT, порты | [Сети Docker и диагностика взаимодействия контейнеров](guides/DOCKER_СЕТИ_И_ДИАГНОСТИКА.md) |
| Docker на Windows | [Установка и работа на Windows](guides/DOCKER_WINDOWS.md) |
| Docker на Linux | [Установка и работа на Linux](guides/DOCKER_LINUX.md) |
| Docker на macOS | [Установка и работа на macOS](guides/DOCKER_MACOS.md) |
| Nginx, сайты и журналы | [Nginx и HTTP на практике](guides/NGINX_HTTP_ПРАКТИКА.md) |
| Администрирование Nginx | [Конфигурации, процессы, порты и журналы](guides/NGINX_АДМИНИСТРИРОВАНИЕ.md) |
| Git и работа с ветками | [Ветки, слияние и инцидентная среда](guides/GIT_ВЕТКИ_И_СЛИЯНИЕ.md) |
| Локальная конфигурация | [Переменные окружения и личный вариант](guides/ПЕРЕМЕННЫЕ_ОКРУЖЕНИЯ.md) |
| FTP, FTPS, SSH, SFTP и FileZilla | [От подключения до передачи файла](guides/SSH_SFTP_FILEZILLA.md) |
| `curl`, Bruno, Postman, Insomnia | [Подробная лаборатория API](guides/АПИ_КЛИЕНТЫ_И_CURL.md) |
| SQL, PostgreSQL, psql | [Пошаговая работа с базой](guides/POSTGRESQL_ПРАКТИКА.md) |

## Что можно открыть и выполнить

- [Набор HTTP-запросов](requests/PM01_Sprint1.http) для VS Code REST Client;
- [Примеры curl](requests/PM01_Sprint1_curl_examples.sh) — показывают GET, не меняя данные;
- [JSON для POST](requests/create-ticket.json) — сперва заменить `unit_code` своим;
- [JSON для PATCH](requests/update-status.json) — изменение статуса заявки;
- [Шаблон дневника](../common/templates/ШАБЛОН_ДНЕВНИКА.md), [отчёт спринта](templates/ШАБЛОН_ОТЧЕТА_СПРИНТ1.md).

## Служебные команды лаборатории

Они находятся в корневой папке `scripts/` и используются при работе со стендом в разных спринтах.

```bash
python3 scripts/select_variant.py 3.5  # укажите свой вариант
python3 scripts/verify_structure.py
bash scripts/preflight.sh
# Ниже — только после изучения Docker и запуска стенда:
bash scripts/import_seed.sh
python3 scripts/check_lab.py
```

Нужно запускать команды **из корня репозитория**. В Linux Codespaces они одинаковы для студентов с Windows, Linux и macOS.
