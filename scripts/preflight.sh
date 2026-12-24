#!/usr/bin/env bash
set -euo pipefail
echo '--- Проверка среды ПМ.01 ---'
for cmd in git node python3 docker; do
  if command -v "$cmd" >/dev/null 2>&1; then echo "OK: $cmd"; else echo "НЕТ: $cmd"; fi
done
if docker compose version >/dev/null 2>&1; then echo 'OK: Docker Compose'; else echo 'НЕТ: Docker Compose'; fi
if [ ! -f .env ]; then echo 'Создайте .env командой: python3 scripts/select_variant.py 1.1'; fi
