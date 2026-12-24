#!/usr/bin/env bash
set -euo pipefail
curl -i http://127.0.0.1:8080/api/health
curl -i http://127.0.0.1:8080/api/info
curl -i http://127.0.0.1:8080/api/tickets
# Для POST смотрите docs/sprint-01/guides/АПИ_КЛИЕНТЫ_И_CURL.md и подставьте свой unit_code.
