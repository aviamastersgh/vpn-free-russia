<!-- page: title=VLESS-подписка на OpenWrt: настройка через NetShift | desc=Как добавить VLESS-подписку на роутер с OpenWrt: требования, установка NetShift, готовые команды uci, автовыбор сервера и частые ошибки. | short=Роутер OpenWrt | icon=router | see=keenetic,android-tv,razdat-vpn,ne-rabotaet | date=2026-12-30 -->

# VLESS-подписка на роутере с OpenWrt

На OpenWrt бесплатную подписку можно добавить ссылкой целиком: программа **NetShift** сама обновляет список и выбирает ответивший сервер. Она продолжает известный Podkop и направляет через VPN только нужные сайты, остальные открываются напрямую.

NetShift – чужой открытый проект в бета-версии, возможны ошибки.

## Что понадобится

- OpenWrt 24.10 или новее.
- Не меньше 25 МБ свободного места. Роутеры с 16 МБ флеш-памяти не подходят.
- Доступ к роутеру по SSH.

Сначала сохраните настройки: LuCI → System → Backup. NetShift меняет настройки dnsmasq и sing-box. Если стоит Getdomains, его нужно удалить.

## Шаг 1. Установите NetShift

```bash
sh <(wget -O - https://raw.githubusercontent.com/yandexru45/netshift/refs/heads/main/install.sh)
```

Установщик спросит, какое ядро поставить. Если памяти достаточно, оставьте стоковый sing-box. В веб-интерфейсе появится раздел **Services → NetShift**. Команда взята со [страницы проекта](https://github.com/yandexru45/netshift): перед запуском проверьте, не изменилась ли она.

## Шаг 2. Добавьте подписку

Выполните команды целиком:

```bash
uci set netshift.free=section
uci set netshift.free.connection_type='proxy'
uci set netshift.free.proxy_config_type='subscription'
uci set netshift.free.subscription_url='https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt'
uci set netshift.free.subscription_update_interval='1h'
uci add_list netshift.free.community_lists='russia_inside'
uci commit netshift
```

Последний список, `russia_inside`, задаёт, какие сайты идут через VPN. То же самое можно настроить в LuCI на вкладках «Подключение» и «Подписка».

## Шаг 3. Проверьте

Откройте **Services → NetShift** и посмотрите, загрузились ли серверы. Затем откройте на телефоне в домашнем Wi-Fi сайт, который раньше не работал. На самом телефоне VPN должен быть выключен, иначе проверка ничего не покажет.

## Если не получилось

- **Раздел не появился в LuCI.** Очистите кэш LuCI и обновите страницу.
- **Подписка не загрузилась.** Роутер может не открывать GitHub. Укажите зеркало: `https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/ru_configs.txt`
- **Работает не у всех.** Проверьте, что на устройстве не включён «Частный DNS» или свой DNS в браузере.

## Вопросы и ответы

**Поддерживает ли OpenWrt ссылку-подписку VLESS?** Сам по себе нет, но её понимает NetShift.

**Чем это лучше VPN на телефоне?** Настраивать нужно один раз, и работает на всех устройствах дома. Вне дома нужен VPN на самом телефоне.
