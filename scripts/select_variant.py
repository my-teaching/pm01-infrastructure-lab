#!/usr/bin/env python3
"""Выбирает вариант из перечня, записывает локальный .env."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
choices = json.loads((root / 'data/variants.json').read_text(encoding='utf-8'))
if len(sys.argv) != 2 or sys.argv[1] not in {v['variant'] for v in choices if not v.get('reserve',False)}:
    print('Использование: python3 scripts/select_variant.py 1.1')
    print('Доступные варианты:', ', '.join(v['variant'] for v in choices if not v.get('reserve',False)))
    sys.exit(2)
variant = next(x for x in choices if x['variant'] == sys.argv[1])
for k in ('company', 'unit', 'unit_code'):
    if any(ch in variant[k] for ch in '\r\n='):
        raise ValueError('Некорректные данные варианта')
lines = [f"COMPANY={variant['company']}", f"VARIANT={variant['variant']}",
         f"UNIT_CODE={variant['unit_code']}", f"UNIT_NAME=\"{variant['unit']}\"",
         'LAB_DB_PASSWORD=local_only_for_training_change_me']
dest = root / '.env'
if dest.exists():
    print('ВНИМАНИЕ: .env уже существует. Вариант не изменён. Сначала остановите стенд и удалите .env вручную.')
    sys.exit(1)
dest.write_text('\n'.join(lines)+'\n', encoding='utf-8')
print(f"Выбран вариант {variant['variant']} — {variant['company']}, {variant['unit_code']}")
print('Файл .env локальный, не добавляйте его в Git. Запуск: docker compose up -d --build')
