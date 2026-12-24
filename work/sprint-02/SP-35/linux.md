s2-01, вариант 3.5 (servicepro, сервисный участок №5, sp-35)

ресурс: каталог /opt/pm01-s2, файл /opt/pm01-s2/status.txt со строкой unit=SP-35.
владелец root, группа s2readers, права каталога 750 (drwxr-x---), файла 640 (-rw-r-----).
пользователь s2operator входит в группу s2readers, s2guest не входит.

проверка до выдачи acl:
- s2operator читает файл (unit=SP-35), при записи получает permission denied;
- s2guest при чтении получает permission denied.

выдача временного доступа гостю:
sudo setfacl -m u:s2guest:x /opt/pm01-s2
sudo setfacl -m u:s2guest:r /opt/pm01-s2/status.txt
getfacl показал user:s2guest:--x для каталога и user:s2guest:r-- для файла.
после этого sudo -u s2guest cat /opt/pm01-s2/status.txt вывел unit=SP-35.

отзыв временного доступа:
sudo setfacl -x u:s2guest /opt/pm01-s2
sudo setfacl -x u:s2guest /opt/pm01-s2/status.txt
после отзыва записи user:s2guest в getfacl нет, команда sudo -u s2guest cat /opt/pm01-s2/status.txt снова возвращает permission denied.

запуск check-service.sh:
1) http://127.0.0.1:8080/api/health -> ok: http 200, exit 0.
2) http://127.0.0.1:8080/does-not-exist -> ошибка: http 404, exit 1.
3) http://127.0.0.1:9999/api/health -> http-ответ не получен (curl error: 7), exit 1.
