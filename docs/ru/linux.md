<!-- page: title=VLESS на Linux: Happ для Ubuntu, Debian, Fedora и Arch | desc=Как поставить бесплатный VLESS VPN на Linux: пакеты Happ deb, rpm и pkg, команды установки, добавление подписки и режим TUN. | short=VPN на Linux | icon=code | see=vless-qr,windows,steam-deck,ne-rabotaet | date=2026-12-30 -->

# VLESS на Linux: Happ для Ubuntu, Debian, Fedora и Arch

Скачайте пакет Happ для своего дистрибутива, установите одной командой и добавьте бесплатную подписку. Терминал нужен только для установки, дальше всё в обычном окне.

## Шаг 1. Скачайте пакет

| Дистрибутив | Процессор x64 | Процессор ARM |
|---|---|---|
| Ubuntu, Debian, Mint | [deb](https://github.com/Happ-proxy/happ-desktop/releases/latest/download/Happ.linux.x64.deb) | [deb](https://github.com/Happ-proxy/happ-desktop/releases/latest/download/Happ.linux.arm64.deb) |
| Fedora | [rpm](https://github.com/Happ-proxy/happ-desktop/releases/latest/download/Happ.linux.x64.rpm) | [rpm](https://github.com/Happ-proxy/happ-desktop/releases/latest/download/Happ.linux.arm64.rpm) |
| Arch, Manjaro | [pkg](https://github.com/Happ-proxy/happ-desktop/releases/latest/download/Happ.linux.x64.pkg.tar.zst) | [pkg](https://github.com/Happ-proxy/happ-desktop/releases/latest/download/Happ.linux.arm64.pkg.tar.zst) |

Все ссылки ведут на GitHub разработчика.

## Шаг 2. Установите

Откройте терминал в папке с файлом и выполните одну команду.

Ubuntu, Debian, Mint:

```bash
sudo apt install ./Happ.linux.x64.deb
```

Fedora:

```bash
sudo dnf install ./Happ.linux.x64.rpm
```

Arch, Manjaro:

```bash
sudo pacman -U Happ.linux.x64.pkg.tar.zst
```

Для ARM замените в имени файла `x64` на `arm64`.

## Шаг 3. Добавьте подписку

Скопируйте ссылку, откройте Happ, нажмите «+» и выберите вставку из буфера обмена:

```text
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
```

Запустите проверку серверов, выберите ответивший и подключитесь.

## Если не получилось

- **Браузер работает через VPN, а другие программы нет.** Включите в Happ режим TUN: он направляет через VPN весь трафик, а не только программы с настройкой прокси.
- **Ни один сервер не отвечает.** Обновите подписку. Подробности – на странице [«VPN не работает»](ne-rabotaet.md).

## Вопросы и ответы

**Есть ли Happ для Linux?** Да, пакеты deb, rpm и pkg.tar.zst для x64 и ARM.

**Поддерживает ли Happ для Linux подписки VLESS?** Да, одной ссылкой, как на телефоне.
