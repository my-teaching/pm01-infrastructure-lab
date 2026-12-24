#!/bin/sh
set -eu
printf 'ПМ.01: первый Docker-образ\n'
printf 'Текущая папка внутри контейнера: '
pwd
printf 'Содержимое каталога:\n'
ls -l /work
