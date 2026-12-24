# Docker на Windows: установка и первый запуск

## Сначала выберите среду

Если вы работаете **в браузерном GitHub Codespaces**, устанавливать Docker на Windows **не требуется**: Docker-in-Docker уже предусмотрен в `.devcontainer/devcontainer.json` учебного репозитория. Все команды `docker compose ...` выполняются в **терминале Codespaces**.

Если нужен **локальный** стенд на своём компьютере, используйте Docker Desktop и подходящий Windows Terminal / PowerShell.

## 1. Установка Docker Desktop

1. Проверьте на [официальной странице Docker Desktop для Windows](https://docs.docker.com/desktop/setup/install/windows-install/) поддерживаемую редакцию Windows, архитектуру, виртуализацию и требования WSL 2.
2. При необходимости включите **Windows Subsystem for Linux (WSL 2)** по [официальной инструкции Microsoft](https://learn.microsoft.com/windows/wsl/install). В PowerShell с нужными правами для поддерживаемых систем это обычно `wsl --install`; после установки может потребоваться перезагрузка.
3. Установите [Docker Desktop](https://www.docker.com/products/docker-desktop/) из официального источника.
4. Запустите Docker Desktop, дождитесь готовности движка. Для нашего проекта нужны **Linux containers**.
5. Откройте **PowerShell** и проверьте:

```powershell
docker version
docker compose version
```

Если видна только версия **Client** и ошибка подключения к **Server**, Docker Desktop ещё не готов либо текущая среда настроена неверно.

## 2. Где открывать учебный репозиторий

Клонируйте **личный**, а не преподавательский репозиторий через Git/VS Code. В PowerShell перейдите в каталог, где находится `compose.yaml`:

```powershell
Get-Location
Get-ChildItem
```

На Windows есть два распространённых варианта: работать с файлами Windows или открыть репозиторий внутри WSL 2. Не смешивайте пути Linux `/home/...` и Windows `C:\...` без понимания, где выполняется команда.

**Важный момент:** наши вспомогательные файлы `*.sh` и `select_variant.py` рассчитаны на Linux/Bash. Для начальной практики надёжнее выполнять их именно **в Codespaces или WSL**, а не прямо в PowerShell. Локальный Docker Desktop может запускать контейнеры, но не делает Bash-команды командами PowerShell.

## 3. Запуск через Codespaces или WSL Bash

```bash
python3 scripts/select_variant.py 3.5
docker compose up -d --build
docker compose ps
curl -i http://127.0.0.1:8080/api/health
```

Если запуск локальный в Windows, откройте `http://127.0.0.1:8080` в браузере Windows. Если в **браузерном Codespaces** — используйте ссылку в **Ports**. Это разные случаи.

## 4. Что ещё часто мешает

- Виртуализация выключена в BIOS/UEFI.
- WSL 2 не установлен или не настроен.
- Антивирус/корпоративная политика блокирует запуск Docker Desktop.
- Порт `8080` уже занят другим приложением.
- Проект находится в защищённом каталоге с ограниченными правами.
- В PowerShell `curl` может работать иначе, чем в Bash; используйте `curl.exe` для единообразия.

Никаких публичных портов для занятий не требуется. Если установка не разрешена на компьютере, используйте Codespaces.


**После установки:** [основные команды Docker](DOCKER_ОСНОВЫ_И_CLI.md) → [первый Dockerfile](DOCKERFILE_ПЕРВЫЙ_ОБРАЗ.md) → [Docker Compose](DOCKER_COMPOSE_С_НУЛЯ.md).
