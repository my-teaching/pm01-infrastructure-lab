# Packet Tracer: VLAN, маршрутизация и ACL

Работайте локально, не в Codespaces. Официальный ресурс: https://www.netacad.com/resources/lab-downloads . Используйте доступную преподавателю совместимую версию Packet Tracer. Файл `.pkt` создаётся вручную; SVG — схема, не готовый проект. Симулятор не подключён к реальной сети Codespaces.

## Сначала выберите компанию

Откройте [индивидуальные параметры](../VARIANTS.md) и [правила доступа S2-03](../tasks/S2-03.md). На PC/Server в Desktop → IP Configuration задайте адрес, маску /24 и свой шлюз. На SRV → Services → HTTP включите HTTP. Для PC–Switch и Switch–Router используйте Copper Straight-Through; Switch–Switch и прямой PC–Router — Copper Cross-Over либо Auto (Automatically Choose Connection Type). На 2960 команды trunk encapsulation не нужны. Проверьте реальные имена интерфейсов (`show ip interface brief`) и состояние линков.

### TechStore

[Магазин: кассы, администрация, серверная](../assets/s2_ts-network.svg). Устройства: R1 (1941), SW1 (2960), PC-CASH, PC-ADMIN, SRV.

- PC-CASH Fa0 ↔ SW1 Fa0/1 (VLAN 10)
- PC-ADMIN Fa0 ↔ SW1 Fa0/3 (VLAN 20)
- SRV Fa0 ↔ SW1 Fa0/5 (VLAN 30)
- SW1 Gi0/1 ↔ R1 Gi0/0 (10,20,30)

Размещайте фильтры на входе соответствующих клиентских подинтерфейсов R1. Правила составьте по условию TechStore.

До ACL: Оба PC: HTTP и ping к SRV; ping между PC в обоих направлениях; ping собственного шлюза.

### LogiTrans

[Склад и диспетчерская: два коммутатора](../assets/s2_lt-network.svg). Устройства: R1 (1941), SW1 и SW2 (2960), PC-WH, PC-DISP, SRV.

- PC-WH Fa0 ↔ SW1 Fa0/2 (VLAN 30)
- PC-DISP Fa0 ↔ SW2 Fa0/4 (VLAN 30)
- SRV Fa0 ↔ SW2 Fa0/6 (VLAN 40)
- SW1 Gi0/1 ↔ SW2 Gi0/2 (30,40)
- SW2 Gi0/1 ↔ R1 Gi0/0 (30,40)

VLAN 30 и 40 нужны на обоих SW; оба trunk пропускают 30,40. Фильтрация на входе клиентского подинтерфейса R1, не на trunk коммутатора.

До ACL: Оба PC: HTTP и ping к SRV; ping между PC через межкоммутаторный trunk; ping собственного шлюза.

### ServicePro

[Сервис: инженерная сеть и гостевой интерфейс](../assets/s2_sp-network.svg). Устройства: R1 (1941), SW1 (2960), PC-ENG1, PC-ENG2, PC-GUEST, SRV.

- PC-ENG1 Fa0 ↔ SW1 Fa0/3 (VLAN 50)
- PC-ENG2 Fa0 ↔ SW1 Fa0/5 (VLAN 50)
- SRV Fa0 ↔ SW1 Fa0/7 (VLAN 60)
- PC-GUEST Fa0 ↔ R1 Gi0/1 (отдельная подсеть, без VLAN)
- SW1 Gi0/1 ↔ R1 Gi0/0 (50,60)

Фильтры на входе Gi0/0.50 и Gi0/1. Gi0/1 — отдельный L3-интерфейс: обычный IP и no shutdown, без dot1Q.

До ACL: Оба инженера и гость: HTTP и ping к SRV; гость ping обоих инженеров и своего шлюза; инженеры ping друг друга.

## От связности к фильтрации

Если нужно повторить команды IOS, используйте главу 08 базы знаний. Там отдельная небольшая сеть и последовательность: VLAN → access-порты → trunk → маршрутизация → ACL. Не копируйте её адреса и порты в свой проект.

| Этап | Контроль |
|---|---|
| Физическая связь | Индикаторы портов, правильный кабель |
| VLAN и access | `show vlan brief` на каждом SW |
| Trunk | `show interfaces trunk` |
| IP и маршрутизация | `show ip interface brief`, `show ip route`, шлюзы PC |
| HTTP и ping до ACL | Отдельно проверить оба протокола |
| ACL | `show access-lists`, `show ip interface` для фильтруемых портов |

Сначала добейтесь базовой связности. Затем составьте правила ACL из условий своей компании, учитывая протоколы и направление. Пример из главы 07 базы знаний показывает wildcard, порядок `permit`/`deny` и неявный запрет. Сохраняйте доступ к собственному шлюзу в соответствии с задачей. Не фильтруйте ответы сервера случайно.

Если после ACL перестал работать разрешённый запрос, проверьте сначала правильность адресов, затем порядок строк и направление. В LogiTrans трафик одной VLAN между коммутаторами не проходит через R1. В ServicePro гостевой интерфейс не требует trunk.

После успешных проверок сохраните конфигурации (`copy running-config startup-config` на каждом SW/R1) и файл `.pkt`. Оформите [network.md](../templates/REPORT.md#s2-03--networkmd) с собственной матрицей до/после ACL.

[Условия S2-03](../tasks/S2-03.md) · [Варианты](../VARIANTS.md) · [Wireshark](WIRESHARK.md) (ознакомление)
