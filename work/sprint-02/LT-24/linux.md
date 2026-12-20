# S2-01 Отчет по Linux (Вариант 2.4, LT-24)

## 1. Настройка ресурса
- Файл: /opt/pm01-s2/status.txt
- Содержимое: unit=LT-24
- Владелец: s2operator
- Группа: s2readers
- Базовые права: 640 (rw-r-----)

## 2. Матрица фактических прав (до ACL)
| Пользователь | Роль | Чтение | Запись | Выполнение |
| :--- | :--- | :--- | :--- | :--- |
| s2operator | владелец | Разрешено | Разрешено | Запрещено |
| s2guest | посторонний | Запрещено | Запрещено | Запрещено |

Фактические проверки:
- s2operator читает файл -> unit=LT-24 (разрешено)
- s2guest читает файл -> Permission denied (отказ)

## 3. Этап выдачи ACL
Команда: sudo setfacl -m u:s2guest:r /opt/pm01-s2/status.txt
После выдачи getfacl содержит:
user:s2guest:r--
mask::r--
s2guest читает файл -> unit=LT-24 (разрешено)

## 4. Этап отзыва ACL
Команда: sudo setfacl -x u:s2guest /opt/pm01-s2/status.txt
После отзыва строка user:s2guest исчезает из getfacl.
s2guest читает файл -> Permission denied (запрещено)

## 5. Итоговая матрица (после отзыва ACL)
| Пользователь | Чтение | Запись | Выполнение |
| :--- | :--- | :--- | :--- |
| s2operator | Разрешено | Разрешено | Запрещено |
| s2guest | Запрещено | Запрещено | Запрещено |

## 6. Проверка матрицы через getfacl
До ACL:
user::rw-
group::r--
other::---

После выдачи ACL:
user::rw-
user:s2guest:r--
group::r--
mask::r--
other::---

После отзыва ACL:
user::rw-
group::r--
other::---
