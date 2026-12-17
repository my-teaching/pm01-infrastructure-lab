# Отчёт S1-03 (Вариант 2.4 — LogiTrans / Склад №4, LT-24)

## 1. docker compose ps
Контейнеры nginx, app, db запущены и работают (healthy/up).

## 2. GET /api/health
HTTP/1.1 200 OK
{"status":"ok","database":"connected","service":"..."}

## 3. POST /api/tickets (unit_code=LT-24)
HTTP/1.1 201 Created
{"ticket":{"id":"<N>","unit_code":"LT-24","title":"Заявка для склада №4 (LogiTrans)", ...}}

## 4. GET /api/tickets
{"count":...,"tickets":[{"id":"<N>","unit_code":"LT-24", ...}]}

## 5. SQL SELECT
id | company | variant | unit_code | title | status
<N> | ... | ... | LT-24 | Заявка для склада №4 (LogiTrans) | open
