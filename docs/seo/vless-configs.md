<!-- page: title=Бесплатные VLESS-конфиги с GitHub: подписка Reality | desc=Бесплатные конфиги VLESS и VLESS Reality с GitHub: одна подписка для Happ, v2rayNG, Hiddify, Karing и v2rayN или отдельные ключи vless://. Обновляются несколько раз в день. | short=VLESS-конфиги | icon=code | top=11 | date=2026-12-29 -->
<!-- NAV:START -->
<p align="center">
  <a href="../../README.md"><img src="../../assets/buttons/back-ru.svg" alt="← На главную" height="44"></a>
  <a href="../../docs/README.md"><img src="../../assets/buttons/docs-ru.svg" alt=" Все инструкции" height="44"></a>
  <a href="https://aviamastersgh.github.io/vpn-free-russia/"><img src="../../assets/buttons/site-ru.svg" alt=" Сайт проекта" height="44"></a>
</p>
<!-- NAV:END -->

# Бесплатные VLESS-конфиги с GitHub

Здесь собраны публичные серверы VLESS, в том числе с Reality. Их можно взять двумя способами: одной подпиской или отдельными ключами.

## Подписка: все конфиги одной ссылкой

```text
https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt
```

Вставьте её в Happ, v2rayNG, Hiddify, Karing или v2rayN. Приложение загрузит список и будет обновлять его само, искать новые ключи не придётся.

| Список | Что внутри | Когда брать |
|---|---|---|
| [Основной](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/ru_configs.txt) | Отобран для России и белых списков | Начните с него |
| [Все](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/all_configs.txt) | Всё, что нашлось в открытых источниках | Если в основном мало рабочих |
| [Проверенные](https://raw.githubusercontent.com/aviamastersgh/vpn-free-russia/main/verified_configs.txt) | До 500 серверов, у которых открыт порт | Если большой список грузится долго |

## Отдельный ключ

На [главной странице](https://aviamastersgh.github.io/vpn-free-russia/#servers) откройте список серверов, выберите протокол VLESS и скопируйте один ключ. Он начинается с `vless://`.

## Чем Reality отличается от обычного VLESS

VLESS – это протокол, а Reality – способ скрыть его. Со стороны соединение похоже на обычный визит на известный сайт, поэтому его труднее распознать. В ключе такой сервер виден по `security=reality`.

## Почему конфиг из списка не работает

- **Сервер уже выключен.** Списки обновляются несколько раз в день, обновите подписку.
- **Порт открыт, но VPN не отвечает.** Наша проверка подтверждает только открытый порт. Рукопожатие VLESS и Reality проверяет само приложение – тестом реальной задержки.
- **Приложение не понимает транспорт.** Для серверов с XHTTP нужен клиент на Xray, например Happ или v2rayNG.

Дальше: [настройка v2rayNG](../ru/v2rayng.md), [настройка Happ](../ru/happ.md), [VPN не работает](../ru/ne-rabotaet.md).

---

<!-- CTA:START -->
<p align="center">
  <a href="https://aviamastersgh.github.io/vpn-free-russia/import/?auto=1&list=ru"><img src="../../assets/buttons/free-ru.svg" alt="Открыть бесплатную подписку" height="76"></a>
  <a href="https://t.me/NosokVPNBot?start=partner_p1_UAkMu8Tkt2ADfJufdfA"><img src="../../assets/buttons/stable-ru.svg" alt="Получить стабильный VPN" height="76"></a>
  <br>
  <a href="https://github.com/aviamastersgh/vpn-free-russia"><img src="../../assets/buttons/star-sm-ru.svg" alt="Сохранить на будущее" height="44"></a>
</p>
<!-- CTA:END -->
