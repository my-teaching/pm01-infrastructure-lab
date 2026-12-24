# Docker на Linux: движок, Compose и учебный проект

## Если вы в GitHub Codespaces

Ничего не устанавливайте на личном Linux: контейнерное окружение уже подготовлено. Выполняйте команды в терминале Codespaces.

## Если запускаете стенд на своём Linux

**Docker Engine** — движок контейнеров; **Docker CLI** — клиент управления; **Compose plugin** — команда `docker compose`. Не путайте её с устаревшей самостоятельной командой `docker-compose`.

Установка зависит от дистрибутива и версии. Пользуйтесь официальными инструкциями:

- [Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [Debian](https://docs.docker.com/engine/install/debian/)
- [Linux: варианты установки](https://docs.docker.com/engine/install/)
- [Compose plugin](https://docs.docker.com/compose/install/linux/)

Не запускайте случайные установочные скрипты из непроверенных источников. В учебной сети или на чужом компьютере согласуйте установку с администратором.

## Проверка

```bash
docker version
docker compose version
docker info
```

Если клиент есть, но daemon недоступен, проверьте службу Docker и свои права. Иногда Docker-команды доступны только через `sudo`; включение пользователя в группу `docker` **почти эквивалентно административному доступу к хосту**, поэтому нельзя считать это безобидным решением проблемы прав.

## Учебный запуск

Из корня личного репозитория:

```bash
python3 scripts/select_variant.py 3.5
docker compose config
docker compose up -d --build
docker compose ps
curl -i http://127.0.0.1:8080/api/health
```

Откройте сайт в браузере на **этой же** Linux-машине по `http://127.0.0.1:8080`. Для доступа с телефона в локальной сети этого недостаточно: в Compose порт опубликован только на loopback. Не ослабляйте привязку к интерфейсу без указания преподавателя.

## Диагностика

- `permission denied` при обращении к Docker socket — права/сервис, а не ошибка приложения.
- `bind: address already in use` — порт занят.
- `no configuration file provided` — смените каталог на корень репозитория.
- Проблемы с SELinux/AppArmor, rootless Docker, правами томов — отдельные темы; не отключайте защитные механизмы без диагностики.

Не выполняйте `docker compose down -v`, если важны данные PostgreSQL. [Объяснение томов и команд](DOCKER_COMPOSE_С_НУЛЯ.md).


**После установки:** [основные команды Docker](DOCKER_ОСНОВЫ_И_CLI.md) → [первый Dockerfile](DOCKERFILE_ПЕРВЫЙ_ОБРАЗ.md) → [Docker Compose](DOCKER_COMPOSE_С_НУЛЯ.md).
