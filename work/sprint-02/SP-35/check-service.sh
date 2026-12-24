#!/usr/bin/env bash

URL="${1:-http://127.0.0.1:8080/api/health}"

HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "$URL" 2>/dev/null)
CURL_STATUS=$?

if [ "$CURL_STATUS" -ne 0 ]; then
  echo "HTTP-ответ не получен (curl error: $CURL_STATUS)" >&2
  exit 1
fi

if [ "$HTTP_CODE" = "200" ]; then
  echo "OK: HTTP 200 для $URL"
  exit 0
else
  echo "Ошибка: HTTP $HTTP_CODE для $URL" >&2
  exit 1
fi
