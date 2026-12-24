# Docker CLI: основные команды

**Команды выполняются в терминале с работающим Docker Engine.** Для лаборатории — в Codespaces. Ниже `pm01-nginx-demo` — имя только демонстрационного контейнера.

| Задача | Команда |
|---|---|
| Версия клиента и сервера | `docker version` |
| Версия Compose | `docker compose version` |
| Скачать образ Nginx | `docker pull nginx:stable-alpine` |
| Список образов | `docker image ls` (`docker images`) |
| Создать Ubuntu-контейнер с терминалом | `docker run --rm -it ubuntu:24.04 bash` |
| Запустить Nginx в фоне | `docker run -d --name pm01-nginx-demo -p 127.0.0.1:18080:80 nginx:stable-alpine` |
| Показать работающие контейнеры | `docker ps` |
| Показать все контейнеры | `docker ps -a` |
| Журнал Nginx | `docker logs --tail 30 pm01-nginx-demo` |
| Shell внутри контейнера | `docker exec -it pm01-nginx-demo sh` |
| Остановить демо | `docker stop pm01-nginx-demo` |
| Перезапустить существующий | `docker start pm01-nginx-demo` |
| Удалить остановленный | `docker rm pm01-nginx-demo` |
| Собрать собственный образ | `docker build -t pm01-hello:1.0 .` (из папки с Dockerfile) |
| Запустить свой одноразовый образ | `docker run --rm pm01-hello:1.0` |
| Показать сервисы Compose | `docker compose config --services` (из корня стенда) |
| Запустить основной стенд | `docker compose up -d --build` (из корня стенда) |
| Состояние основного стенда | `docker compose ps` |
| Журналы веб-сервера стенда | `docker compose logs --tail 30 nginx` |

**Разница `run` и `exec`:** `run` создаёт новый контейнер, `exec` добавляет процесс в уже работающий. **Разница `stop` и `rm`:** `stop` останавливает, `rm` удаляет контейнер. `docker compose down -v` не используется для повседневной остановки: она может удалить том с БД.

**Документация:** [Docker Run](https://docs.docker.com/reference/cli/docker/container/run/) · [Docker Compose](https://docs.docker.com/compose/).
