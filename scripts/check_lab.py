#!/usr/bin/env python3
"""Быстрая проверка трёх HTTP-маршрутов. Не меняет данные."""
import json, urllib.request
for path in ('/','/api/health','/api/info'):
    url = 'http://127.0.0.1:8080' + path
    try:
        with urllib.request.urlopen(url,timeout=8) as response:
            text = response.read(500).decode('utf-8','replace')
            print(f'{path}: HTTP {response.status} — {text[:160]}')
    except Exception as exc:
        print(f'{path}: ОШИБКА — {exc}')
        raise SystemExit(1)
