# Docker на macOS: установка и запуск

## В Codespaces ничего дополнительно устанавливать не нужно

Основная лаборатория работает в браузере. Docker выполняется **внутри Linux Codespace**, независимо от того, с какой операционной системы открылся GitHub.

## Локальный запуск на Mac

1. Проверьте версию macOS и архитектуру процессора: Apple Silicon (`arm64`) или Intel (`x86_64`).
2. Скачайте соответствующий Docker Desktop с [официальной страницы для macOS](https://docs.docker.com/desktop/setup/install/mac-install/).
3. Установите Docker Desktop и разрешите необходимые системные действия, запустите программу.
4. Дождитесь, пока Docker Engine будет готов.
5. Откройте Terminal и проверьте:

```bash
docker version
docker compose version
```

Docker Desktop использует виртуализированное Linux-окружение; контейнер не является отдельной macOS-программой.

## Запуск стенда

Перейдите в папку личного репозитория (с `compose.yaml`) и выполните:

```bash
python3 scripts/select_variant.py 3.5
docker compose up -d --build
docker compose ps
curl -i http://127.0.0.1:8080/api/health
```

Откройте на том же Mac `http://127.0.0.1:8080`. При работе в Codespaces используйте адрес из вкладки **Ports**, а не локальный URL Mac.

## На что обратить внимание

- Если написано `Cannot connect to Docker daemon`, сначала проверьте Docker Desktop.
- Если `8080` занят — убедитесь, что параллельно не работает другой веб-сервер.
- Не удаляйте контейнеры и тома без понимания последствий.
- На Apple Silicon для большинства наших официальных образов есть ARM-сборки, но универсальные сторонние образы иногда требуют отдельной архитектурной совместимости.

Дополнительно: [Docker Compose с нуля](DOCKER_COMPOSE_С_НУЛЯ.md) и [архитектура стенда](КАРТА_АРХИТЕКТУРЫ.md).


**После установки:** [основные команды Docker](DOCKER_ОСНОВЫ_И_CLI.md) → [первый Dockerfile](DOCKERFILE_ПЕРВЫЙ_ОБРАЗ.md) → [Docker Compose](DOCKER_COMPOSE_С_НУЛЯ.md).
