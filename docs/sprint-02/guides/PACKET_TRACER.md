# Packet Tracer: VLAN, маршрутизация и ACL

Программа устанавливается на локальный компьютер, не в Codespaces. Официальный ресурс: https://www.netacad.com/resources/lab-downloads . Используйте доступную преподавателю версию 8.2.x или совместимую актуальную; старую сборку скачивайте только из официального источника, если она доступна. Войдите в учебный аккаунт Cisco при необходимости.

## Соберите топологию

- TechStore: [магазины и учёт](../assets/s2_ts-network.svg).
- LogiTrans: [диспетчеры и логистика](../assets/s2_lt-network.svg).
- ServicePro: [инженеры и обслуживание](../assets/s2_sp-network.svg).

Добавьте Router 1941, Switch 2960, два PC и Server. Кабель Copper Straight-Through. Подключите PC и Server к своим Fa-портам, Gi0/1 коммутатора к Gi0/0 маршрутизатора. На PC и Server откройте Desktop → IP Configuration; введите адрес, /24 (255.255.255.0) и шлюз из [таблицы](../VARIANTS.md). На Server → Services → HTTP включите HTTP. Если имена интерфейсов отличаются, используйте фактические из `show ip interface brief`.

## Пример на отдельной учебной сети

Пример VLAN 10/20, адреса 192.168.10.0/24 и 192.168.20.0/24; НЕ копируйте их в свой вариант. Команды IOS вводите по строкам в CLI.

```text
enable
configure terminal
vlan 10
 name CLIENTS
exit
vlan 20
 name SERVERS
exit
interface range fa0/1 - 2
 switchport mode access
 switchport access vlan 10
exit
interface fa0/3
 switchport mode access
 switchport access vlan 20
exit
interface gi0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
exit
end
show vlan brief
show interfaces trunk
```

Access-порт относится к одной VLAN; trunk переносит кадры нескольких VLAN с метками 802.1Q. На 2960 не требуется `switchport trunk encapsulation dot1q`. Если порты не смежные, настраивайте каждый отдельно. Маршрутизатор:

```text
enable
configure terminal
interface gi0/0
 no shutdown
exit
interface gi0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
exit
interface gi0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
exit
end
show ip interface brief
show ip route
```

До ACL проверьте ping между клиентом и сервером, затем откройте `http://192.168.20.10` в браузере PC (в примере Server имеет .10). Повторите при первом таймауте ARP. После успешной маршрутизации настройте фильтр:

```text
configure terminal
ip access-list extended S2_CLIENTS
 permit tcp 192.168.10.0 0.0.0.255 host 192.168.20.10 eq 80
 deny ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255
 permit ip any any
exit
interface gi0/0.10
 ip access-group S2_CLIENTS in
exit
end
show access-lists
show ip interface gi0/0.10
```

Wildcard 0.0.0.255 соответствует /24. ACL проверяется сверху вниз, первое совпадение определяет результат. `in` — при поступлении с VLAN клиентов на маршрутизатор. HTTP к серверу разрешён, ping к серверу запрещён; остальные обращения в данном примере разрешены последней строкой. Это не полноценный межсетевой экран и не двусторонняя политика. Проверьте HTTP и ping с обоих PC, проверьте счётчики (если доступны в модели). Если ACL блокирует всё, проверьте адреса, порядок строк и направление.

На обоих устройствах `copy running-config startup-config` (подтвердить Enter). Затем File → Save As → `network.pkt`. Сохраните также `network.md`: адреса, порты, правила, результаты до/после. Файл `.pkt` создаётся в Packet Tracer вручную; SVG — схема, не готовый проект. Симулятор не подключён к реальной сети Codespaces.
