"""Проверка из корня стенда. Не создаёт базы, файлы и контейнеры."""
import argparse
import json
from pathlib import Path
import re
import shutil
import socket
import subprocess
import sys


def command(*args):
    # Не выводим конфигурацию Compose и содержимое переменных окружения.
    result = subprocess.run(args, capture_output=True, text=True, timeout=15)
    if result.returncode:
        raise RuntimeError("Не удалось выполнить " + " ".join(args[:3]))
    return result.stdout.strip()


def check(variant, ready):
    if not Path(".git").exists():
        sys.exit("Откройте корень своего проекта, где находятся .git и compose.yaml.")
    branch = command("git", "branch", "--show-current")
    incident = branch == "sprint-04/incident-04"
    if not incident and (ready or branch != "sprint-04/base"):
        sys.exit("Проверьте ветку. Для S4-01 нужна sprint-04/base, для INC-04 — sprint-04/incident-04.")

    issues = []
    files = ("app/server.mjs", "app/http-errors.mjs", "app/validation.mjs",
             "app/package.json", "app/Dockerfile", "compose.yaml", "nginx/default.conf",
             "database/001_schema.sql", "scripts/select_variant.py", "data/variants.json")
    tracked = set(command("git", "ls-files", "-z").split("\0"))
    for name in files:
        p = Path(name)
        if p.is_symlink() or not p.is_file() or not p.stat().st_size:
            issues.append("Нет обычного непустого файла " + name)
        elif name not in tracked:
            issues.append("Файл не отслеживается Git и не попадёт в новый Codespace: " + name)
    if command("git", "status", "--porcelain", "--untracked-files=no"):
        issues.append("Проверьте изменения через git status. Не перезаписывайте свою работу.")
    if issues:
        sys.exit("\n".join(issues))

    variants = json.loads(Path("data/variants.json").read_text(encoding="utf-8"))
    active = {v["variant"]: v for v in variants if not v.get("reserve")}
    if variant not in active or (incident and variant not in ("1.1", "2.1", "3.1")):
        sys.exit("Для INC-04 укажите вариант ведущего (1.1, 2.1 или 3.1), для S4-01 — свой.")
    chosen = active[variant]
    print("Ожидаем:", branch, chosen["company"], variant, chosen["unit_code"])

    # Второй экземпляр приложения должен уметь выбирать другую базу.
    server = Path("app/server.mjs").read_text(encoding="utf-8")
    if not re.search(r"(?m)^\s*database\s*:\s*process\.env\.DB_NAME\b", server):
        issues.append("Сверьте настройку database в app/server.mjs. Нужна поддержка DB_NAME.")
    if "pg" not in json.loads(Path("app/package.json").read_text(encoding="utf-8")).get("dependencies", {}):
        issues.append("В app/package.json не найден драйвер pg.")
    tools = ["bash", "curl", "docker", "sha256sum", "grep", "mktemp", "tar", "diff"]
    if incident:
        tools.extend(["head", "shuf", "realpath"])
    for tool in tools:
        if not shutil.which(tool):
            issues.append("Не найдена команда " + tool + ". Проверьте среду Codespace.")
    if issues:
        sys.exit("\n".join(issues))

    command("docker", "compose", "version")
    services = command("docker", "compose", "config", "--services").splitlines()
    if not {"nginx", "db", "app"}.issubset(services):
        sys.exit("Проверьте compose.yaml. Нужны службы db, app и nginx.")
    names = command("docker", "ps", "-a", "--format", "{{.Names}}").splitlines()
    if incident:
        if "pm04-api" in names:
            sys.exit("Контейнер pm04-api уже существует. Откройте раздел «Продолжение работы».")
        # На этом этапе второй API ещё не должен работать.
        with socket.socket() as sock:
            try:
                sock.bind(("127.0.0.1", 18081))
            except OSError:
                sys.exit("Не удалось занять порт 18081. Не останавливайте чужие службы.")
    if not ready:
        print("Проверены файлы, инструменты и Docker. Дальше проверьте запуск по инструкции.")
        return

    # После запуска исходного стенда читаем только состояние служб и баз.
    def query(sql):
        return command("docker", "compose", "exec", "-T", "db", "psql", "-XAt",
                       "-U", "labuser", "-d", "labdb", "-c", sql)

    if query("SELECT count(*) FROM pg_database WHERE datname='inc04'") != "0":
        sys.exit("База inc04 уже существует. Не повторяйте подготовку. См. «Продолжение работы».")
    if query("SELECT to_regclass('public.tickets') IS NOT NULL") != "t":
        sys.exit("В labdb нет таблицы public.tickets. Проверьте database/001_schema.sql.")

    def api(path):
        return json.loads(command("curl", "-fsS", "--max-time", "8", "--noproxy", "*",
                                  "http://127.0.0.1:8080/api/" + path))

    info = api("info")
    if any(info.get(k) != chosen[k] for k in ("company", "variant", "unit_code")):
        sys.exit("На 8080 выбран другой вариант. Сверьте /api/info с карточкой ведущего.")
    if api("health").get("database") != "connected":
        sys.exit("Нет подтверждения связи с БД. Проверьте docker compose ps.")
    print("Исходный API отвечает, вариант верный, inc04 пока нет. Продолжайте с шага 13.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", help="Ваш вариант, например 1.1")
    parser.add_argument("--ready", action="store_true", help="После запуска 8080, до подготовки INC-04")
    args = parser.parse_args()
    try:
        check(args.variant, args.ready)
    except (OSError, RuntimeError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError, AttributeError) as error:
        print(error if isinstance(error, RuntimeError) else "Проверьте файлы, Docker и ответы API.")
        sys.exit("Остановитесь. Проверьте docker compose ps и покажите преподавателю вывод без секретов.")
