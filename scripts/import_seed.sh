#!/usr/bin/env bash
set -euo pipefail
if [ ! -f .env ]; then echo 'Не выбран вариант'; exit 2; fi
set -a; source .env; set +a
file="database/seeds/${UNIT_CODE}.sql"
if [ ! -f "$file" ]; then echo "Нет данных варианта: $file"; exit 2; fi
docker compose exec -T db psql -v ON_ERROR_STOP=1 -U labuser -d labdb < "$file"
echo "Синтетические данные варианта ${UNIT_CODE} загружены"
