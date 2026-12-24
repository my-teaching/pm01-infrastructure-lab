"""Сверяем исходные файлы до работы с INC-03. Данные и настройки не изменяем."""
from pathlib import Path
import json
import shutil
import subprocess
import sys

root = Path.cwd()
if not (root / ".git").exists():
    sys.exit("Откройте корень личного репозитория, где лежат compose.yaml и папка app.")
if not shutil.which("git"):
    sys.exit("Не найден Git. Проверьте терминал Codespace.")

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

if len(sys.argv) != 2:
    sys.exit("Укажите вариант ведущего, например 1.1")
variant = sys.argv[1]
branch = git("branch", "--show-current")
issues = []
print("Ветка:", branch or "не выбрана")
if branch not in ("sprint-03/base", "sprint-03/incident-03"):
    issues.append("Сверьте ветку с инструкцией третьего спринта.")
for command in ("node", "bash", "tar", "sha256sum", "docker"):
    if not shutil.which(command):
        issues.append("Нет команды " + command + ". Проверьте среду Codespace.")

files = ["compose.yaml", "nginx/default.conf", "app/Dockerfile", "app/package.json",
         "app/server.mjs", "app/http-errors.mjs", "app/validation.mjs",
         "database/001_schema.sql", "scripts/select_variant.py", "scripts/import_seed.sh",
         "data/variants.json"]
try:
    records = json.loads(Path("data/variants.json").read_text(encoding="utf-8"))
    codes = [v["unit_code"] for v in records if v["variant"] == variant and not v.get("reserve")]
    if len(codes) == 1:
        print("Проверьте этот код в /api/info:", codes[0])
        files.append("database/seeds/" + codes[0] + ".sql")
    else:
        issues.append("Сверьте номер варианта с карточкой.")
except (OSError, ValueError, KeyError, TypeError):
    issues.append("Не удалось прочитать список вариантов data/variants.json.")

# Проверяем именно те файлы, которые попадут в новый Codespace из Git.
tracked = set(git("ls-files", "-z").split("\0"))
for name in files:
    path = Path(name)
    if not path.is_file() or path.is_symlink() or not path.stat().st_size:
        issues.append("Нет обычного непустого файла " + name)
    elif name not in tracked:
        issues.append("Файл есть только локально: " + name)
    elif path.suffix in (".mjs", ".conf"):
        text = path.read_text(encoding="utf-8", errors="replace")
        if name == "app/server.mjs" and (
            text.count("      await pool.query('SELECT 1');\n") != 1
            or "pool.on('error'" not in text or "./http-errors.mjs" not in text
        ):
            issues.append("Версия app/server.mjs отличается от исходной для INC-03.")
        if name == "nginx/default.conf" and (
            text.count("    location / {\n") != 1 or "/s3-audit/" in text
        ):
            issues.append("Сверьте nginx/default.conf с исходной версией.")
if git("status", "--porcelain", "--untracked-files=no"):
    issues.append("Есть несохранённые в коммите изменения. Проверьте git status.")
for path in (Path("checksums.sha256"), Path("web/public/s3-audit"), Path.home() / "INC-03-trusted"):
    if path.exists():
        issues.append("Уже есть " + path.name + ". Не удаляйте материалы и не повторяйте подготовку.")
if issues:
    for issue in issues:
        print("Проверьте:", issue)
    sys.exit("Остановитесь и покажите преподавателю вывод без паролей.")
print("Исходные файлы на месте. До запуска отдельно проверьте Compose, вариант и ответы API.")
