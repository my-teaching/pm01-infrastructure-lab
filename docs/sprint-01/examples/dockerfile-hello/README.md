# Учебный пример Dockerfile

Этот каталог независим от основного `compose.yaml`, Nginx, Node.js и PostgreSQL. Он показывает пять инструкций Dockerfile: `FROM`, `WORKDIR`, `COPY`, `RUN`, `CMD`.

Из корня личного стенда откройте терминал Codespaces и выполните:

```bash
cd docs/sprint-01/examples/dockerfile-hello
docker build -t pm01-hello:1.0 .
docker run --rm pm01-hello:1.0
```

Измените сообщение в `hello.sh` и **не пересобирайте** образ. Повторный запуск покажет старую версию. Затем выполните `docker build` ещё раз и сравните результат.

Полное объяснение: [Dockerfile](../../guides/DOCKERFILE_ПЕРВЫЙ_ОБРАЗ.md) и [Docker CLI](../../guides/DOCKER_ОСНОВЫ_И_CLI.md).
