#!/bin/bash
# Скрипт проверки сервиса (Вариант 2.4, LT-24)
URL="${1:-http://127.0.0.1:8080/variants/LT-24/}"
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "$URL" 2>/dev/null)

if [ -z "$HTTP_CODE" ] || [ "$HTTP_CODE" = "000" ]; then
    echo "ERROR: сервер недоступен (HTTP 000) — $URL"
    exit 1
fi

if [ "$HTTP_CODE" -eq 200 ]; then
    echo "OK: $URL вернул 200"
    exit 0
else
    echo "ERROR: $URL вернул $HTTP_CODE"
    exit 1
fi
