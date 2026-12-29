"""Privacy policy and terms of use. Every sentence must stay true: change it together with the code.

What the site stores: site/assets/app.js. What Growth Agent takes from Google: the scope webmasters.readonly, nothing else.
"""
ISSUES = "https://github.com/aviamastersgh/vpn-free-russia/issues"
POLICY = "https://developers.google.com/terms/api-services-user-data-policy"
PERMS = "https://myaccount.google.com/permissions"
DATE = "2026-12-30"

LEGAL = {
    "privacy": {
        "ru": ("Политика конфиденциальности", "Какие данные собирает сайт vpn-free-russia, что хранится в браузере и что получает из Google служебное приложение growth-agent.", [
            ("Коротко", ["На сайте нет регистрации и рекламных трекеров. Мы не просим имя, почту или телефон и не продаём данные. Ссылка на Telegram-бот с VPN – партнёрская."]),
            ("Счётчик посещений", ["Сайт использует GoatCounter. Он работает без cookie и считает просмотры страниц и нажатия кнопок: откуда пришёл посетитель, браузер, систему, размер экрана и страну. Подписки, ключи серверов и содержимое буфера обмена в счётчик не отправляются.", "Счётчик можно заблокировать в браузере: сайт продолжит работать."]),
            ("Что хранится в браузере", ["Выбранная тема, выбранное приложение и короткая очередь событий счётчика. Эти данные удаляются вместе с данными сайта в настройках браузера."]),
            ("Другие сервисы", ["Сайт размещён на GitHub Pages, списки серверов загружаются с GitHub и его зеркал. Эти сервисы, как любой хостинг, видят IP-адрес. У приложений, магазинов и Telegram-бота по ссылкам с сайта свои правила.", "VPN-серверы из списков принадлежат третьим лицам. Мы не управляем ими и не знаем, что они записывают."]),
            ("Приложение growth-agent и данные Google", [
                "growth-agent – внутренний инструмент владельца сайта. Посетителям сайта он не нужен и вход через Google им не предлагает.",
                "С разрешения владельца приложение получает доступ только на чтение к Google Search Console: запросы, страницы, показы, клики и позиции сайта. К почте, контактам и файлам доступа нет.",
                "Данные хранятся на сервере владельца, ключ доступа зашифрован. Они нужны, чтобы видеть, как сайт находят в поиске, и улучшать его страницы. Обобщённые показатели и тексты поисковых запросов могут передаваться в OpenAI, чтобы подготовить черновики текстов и проверить выводы. Для рекламы данные не используются, не продаются и больше никому не передаются.",
                f"Использование данных, полученных через Google API, соответствует [Google API Services User Data Policy]({POLICY}), включая требования Limited Use.",
                f"Доступ можно отозвать в приложении или на странице [разрешений аккаунта Google]({PERMS}). Сохранённая статистика удаляется вместе с базой приложения."]),
            ("Вопросы", [f"Напишите в [Issues на GitHub]({ISSUES}). Обращения там видны всем, поэтому не указывайте личные данные."])]),
        "en": ("Privacy policy", "What data the vpn-free-russia site collects, what is kept in the browser and what the internal growth-agent app receives from Google.", [
            ("In short", ["The site has no sign-up and no advertising trackers. We do not ask for a name, email or phone number, and we do not sell data. The link to the Telegram VPN bot is a partner link."]),
            ("Visit counter", ["The site uses GoatCounter. It works without cookies and counts page views and button presses: referrer, browser, system, screen size and country. Subscriptions, server keys and clipboard contents are never sent to it.", "You can block the counter in your browser: the site keeps working."]),
            ("What is kept in the browser", ["The chosen theme, the chosen app and a short queue of counter events. They are removed together with the site data in the browser settings."]),
            ("Other services", ["The site is hosted on GitHub Pages, and server lists are loaded from GitHub and its mirrors. Like any host, they see an IP address. Apps, stores and the Telegram bot linked from the site have their own rules.", "The VPN servers in the lists belong to third parties. We do not run them and do not know what they log."]),
            ("The growth-agent app and Google data", [
                "growth-agent is an internal tool of the site owner. Visitors do not need it and are never offered to sign in with Google.",
                "With the owner's permission, the app gets read-only access to Google Search Console: queries, pages, impressions, clicks and positions of the site. It has no access to mail, contacts or files.",
                "The data is stored on the owner's server, and the access key is encrypted. It is used to see how the site is found in search and to improve its pages. Aggregated figures and the text of search queries may be sent to OpenAI to prepare drafts and check conclusions. The data is not used for advertising, is not sold and is not passed to anyone else.",
                f"The use of information received from Google APIs adheres to the [Google API Services User Data Policy]({POLICY}), including the Limited Use requirements.",
                f"Access can be revoked in the app or on the [Google Account permissions]({PERMS}) page. Stored statistics are deleted together with the app's database."]),
            ("Questions", [f"Open an [issue on GitHub]({ISSUES}). Issues are public, so do not include personal data."])]),
    },
    "terms": {
        "ru": ("Условия использования", "Условия использования сайта vpn-free-russia и служебного приложения growth-agent.", [
            ("Что это за сайт", ["vpn-free-russia собирает публичные VPN-конфигурации из открытых источников и публикует их бесплатно. Регистрация не нужна."]),
            ("Без гарантий", ["Серверы принадлежат третьим лицам. Мы проверяем только, отвечает ли адрес, и не обещаем, что сервер работает, безопасен или останется доступным. Не передавайте через публичные серверы пароли и платёжные данные без дополнительной защиты."]),
            ("Ответственность", ["Сайт и списки предоставляются как есть. Соблюдайте законы своей страны и не используйте серверы для атак, спама и другого вреда."]),
            ("Партнёрская ссылка", ["Ссылка на Telegram-бот с VPN партнёрская: владелец сайта может получить вознаграждение. Условия и цены определяет сам бот."]),
            ("Приложение growth-agent", ["Это внутренний инструмент владельца сайта для чтения статистики поиска. Другим людям доступ к нему не предоставляется."]),
            ("Вопросы", [f"Напишите в [Issues на GitHub]({ISSUES})."])]),
        "en": ("Terms of use", "Terms of use of the vpn-free-russia site and the internal growth-agent app.", [
            ("What this site is", ["vpn-free-russia collects public VPN configurations from open sources and publishes them free of charge. No sign-up is needed."]),
            ("No guarantees", ["The servers belong to third parties. We only check that an address responds and do not promise that a server works, is safe or will stay available. Do not send passwords or payment data through public servers without extra protection."]),
            ("Responsibility", ["The site and the lists are provided as is. Follow the laws of your country and do not use the servers for attacks, spam or other harm."]),
            ("Partner link", ["The link to the Telegram VPN bot is a partner link: the site owner may receive a reward. The bot itself sets its terms and prices."]),
            ("The growth-agent app", ["It is an internal tool of the site owner for reading search statistics. Access is not provided to anyone else."]),
            ("Questions", [f"Open an [issue on GitHub]({ISSUES})."])]),
    },
}
