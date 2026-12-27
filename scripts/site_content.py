"""Copy for the static site. One dict per language; ru/en are complete.

Rules: plain sentences, "–" in Russian, no "ваш", CTA says what happens.
Partner trial block exists only in RU (the bot is Russian-only).
"""

PARTNER = "https://t.me/NosokVPNBot?start=partner_p1_UAkMu8Tkt2ADfJufdfA"

# One-tap import links (verified formats). {u} = raw URL, {e} = URL-encoded, {n} = name.
DEEPLINKS = {
    "Hiddify": "hiddify://import/{u}#{n}",
    "Happ": "happ://add/{u}",
    "INCY": "incy://import/{u}",
    "v2rayNG": "v2rayng://install-config?url={e}&name={n}",
    "Streisand": "streisand://import/{u}#{n}",
    "Karing": "karing://install-config?url={e}&name={n}",
    "v2Box": "v2box://install-sub?url={e}&name={n}",
}
IMPORT_APPS = {
    "android": ["Happ", "INCY", "Hiddify", "v2rayNG", "Karing"],
    "ios": ["Happ", "INCY", "Streisand", "v2Box", "Karing"],
    "windows": ["Hiddify", "Happ", "Karing"],
    "macos": ["Hiddify", "Happ", "Karing"],
}
STORE = {
    ("Hiddify", "android"): "https://github.com/hiddify/hiddify-next/releases",
    ("Hiddify", "windows"): "https://github.com/hiddify/hiddify-next/releases", ("Hiddify", "macos"): "https://github.com/hiddify/hiddify-next/releases",
    ("Happ", "android"): "https://play.google.com/store/apps/details?id=com.happproxy", ("Happ", "ios"): "https://apps.apple.com/us/app/happ-proxy-utility/id6504287215",
    ("Happ", "windows"): "https://github.com/Happ-proxy/happ-desktop/releases", ("Happ", "macos"): "https://apps.apple.com/us/app/happ-proxy-utility/id6504287215",
    ("INCY", "android"): "https://docs.incy.cc/", ("INCY", "ios"): "https://docs.incy.cc/",
    ("v2rayNG", "android"): "https://github.com/2dust/v2rayNG/releases",
    ("Streisand", "ios"): "https://apps.apple.com/us/app/streisand/id6450534064",
    ("v2Box", "ios"): "https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690",
    ("Karing", "android"): "https://github.com/KaringX/karing/releases", ("Karing", "ios"): "https://apps.apple.com/us/app/karing/id6472431552",
    ("Karing", "windows"): "https://github.com/KaringX/karing/releases", ("Karing", "macos"): "https://github.com/KaringX/karing/releases",
}

IMPORT_TEXT = {
    "ru": dict(title="Добавить VPN-подписку в приложение в одно касание", desc="Импорт бесплатной VPN-подписки в Happ, INCY, Hiddify, v2rayNG, Streisand, Karing и v2Box одним нажатием.",
               h="Добавить подписку в приложение", p="Выберите установленное приложение – подписка добавится сама. Устройство определено автоматически.",
               add="Добавить в {app}", get="Скачать", miss="Если приложение не открылось, оно не установлено. Скачайте его кнопкой справа и нажмите «Добавить» ещё раз.",
               other="Другой клиент (NekoBox, v2rayN и другие): скопируйте ссылку и добавьте её вручную."),
    "en": dict(title="Add a VPN subscription to your app in one tap", desc="One-tap import of the free VPN subscription into Hiddify, Happ, v2rayNG, Streisand, Karing and v2Box.",
               h="Add the subscription to an app", p="Pick an installed app – the subscription is added automatically. Your device is detected for you.",
               add="Add to {app}", get="Download", miss="If nothing opened, the app is not installed. Download it with the button on the right and tap “Add” again.",
               other="Another client (NekoBox, v2rayN and others): copy the link and add it manually."),
    "zh": dict(title="一键将 VPN 订阅导入客户端", desc="一键把免费 VPN 订阅导入 Hiddify、Happ、v2rayNG、Streisand、Karing 和 v2Box。",
               h="导入到客户端", p="选择已安装的客户端，订阅会自动添加。已自动识别你的设备。",
               add="导入到 {app}", get="下载", miss="如果没有打开应用，说明尚未安装。安装后再点一次。", other="其他客户端（NekoBox、v2rayN 等）：复制链接后手动添加。"),
    "fa": dict(title="افزودن سابسکریپشن VPN به برنامه با یک لمس", desc="افزودن سابسکریپشن رایگان به Hiddify، Happ، v2rayNG، Streisand، Karing و v2Box با یک لمس.",
               h="افزودن سابسکریپشن به برنامه", p="برنامه نصب‌شده را انتخاب کنید تا سابسکریپشن خودکار اضافه شود. دستگاه شما خودکار تشخیص داده شد.",
               add="افزودن به {app}", get="دانلود", miss="اگر برنامه باز نشد، نصب نیست. آن را نصب کنید و دوباره بزنید.", other="کلاینت دیگر (NekoBox، v2rayN و ...): لینک را کپی و دستی اضافه کنید."),
    "tr": dict(title="VPN aboneliğini uygulamaya tek dokunuşla ekle", desc="Ücretsiz VPN aboneliğini Hiddify, Happ, v2rayNG, Streisand, Karing ve v2Box'a tek dokunuşla ekle.",
               h="Aboneliği uygulamaya ekle", p="Yüklü uygulamayı seç – abonelik otomatik eklenir. Cihazın otomatik algılandı.",
               add="{app} uygulamasına ekle", get="İndir", miss="Uygulama açılmadıysa yüklü değildir. Yükleyip düğmeye tekrar bas.", other="Başka istemci (NekoBox, v2rayN vb.): bağlantıyı kopyala ve elle ekle."),
    "ar": dict(title="أضف اشتراك VPN إلى التطبيق بلمسة واحدة", desc="استيراد اشتراك VPN المجاني إلى Hiddify و Happ و v2rayNG و Streisand و Karing و v2Box بلمسة واحدة.",
               h="إضافة الاشتراك إلى التطبيق", p="اختر التطبيق المثبّت وسيُضاف الاشتراك تلقائياً. تم التعرف على جهازك تلقائياً.",
               add="إضافة إلى {app}", get="تنزيل", miss="إذا لم يُفتح التطبيق فهو غير مثبّت. ثبّته ثم اضغط الزر مرة أخرى.", other="عميل آخر (NekoBox و v2rayN وغيرها): انسخ الرابط وأضفه يدوياً."),
}

CLIENTS = {
    "android": [("v2rayNG", "https://github.com/2dust/v2rayNG/releases"),
                ("Hiddify", "https://github.com/hiddify/hiddify-next/releases"),
                ("Karing", "https://github.com/KaringX/karing/releases"),
                ("NekoBox", "https://github.com/MatsuriDayo/NekoBoxForAndroid/releases"),
                ("Happ", "https://play.google.com/store/apps/details?id=com.happproxy")],
    "ios": [("Streisand", "https://apps.apple.com/us/app/streisand/id6450534064"),
            ("v2Box", "https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690"),
            ("Karing", "https://apps.apple.com/us/app/karing/id6472431552"),
            ("Happ", "https://apps.apple.com/us/app/happ-proxy-utility/id6504287215")],
    "windows": [("v2rayN", "https://github.com/2dust/v2rayN/releases"),
                ("Hiddify", "https://github.com/hiddify/hiddify-next/releases"),
                ("Karing", "https://github.com/KaringX/karing/releases")],
    "macos": [("Hiddify", "https://github.com/hiddify/hiddify-next/releases"),
              ("Karing", "https://github.com/KaringX/karing/releases"),
              ("v2rayN", "https://github.com/2dust/v2rayN/releases")],
}

LANGS = {
"ru": dict(
    th=("Протокол", "Сервер", "Название"), facts=[("{pool} конфигураций в пуле", "Собраны из 8 открытых источников"), ("Обновление каждые 2 часа", "Без ручных правок и устаревших ключей"), ("{stars} звёзд на GitHub", "Открытый код и прозрачная проверка")],
    name="Русский", dir="ltr", tz="Europe/Moscow", tzname="по Москве", readme="README.md",
    title="Бесплатный VPN для России – рабочие конфиги VLESS Reality, обновление каждые 2 часа",
    description="Бесплатные VPN-подписки для России: VLESS Reality, Hysteria2, Trojan, VMess, Shadowsocks. Подписка для v2rayNG, Hiddify, Happ, Karing и Streisand без регистрации, обновляется каждые 2 часа.",
    h1="Бесплатный VPN для России",
    lead="Готовые подписки VLESS Reality, Hysteria2 и Trojan для v2rayNG, Hiddify, Happ, Karing и Streisand. Без регистрации и оплаты, список обновляется каждые 2 часа.",
    nav=[("sub", "Подписка"), ("connect", "Как подключить"), ("servers", "Серверы"), ("guides", "Инструкции"), ("faq", "FAQ")],
    menu_theme="Тёмная тема", menu_lang="Язык", menu_github="GitHub",
    tabs=[("ru", "Основной", "Рекомендуем начать с этого списка – в том числе для мобильного интернета с белыми списками"), ("all", "Все", "Второй шаг – если в основном мало рабочих серверов"), ("verified", "Проверенные", "Только серверы, прошедшие TCP-проверку")],
    copy="Скопировать ссылку", copied="Ссылка скопирована", copy_short="Скопировать", copied_short="Скопировано",
    fresh="Обновлено {date} в {time} {tz}. TCP-проверку прошли {n} серверов.",
    open_raw="Открыть файл",
    trial_h="Получить стабильный VPN",
    trial_p="Для тех, кто не хочет менять серверы вручную. Есть бесплатный пробный период, подключение в Telegram-боте.",
    trial_btn="Попробовать VPN бесплатно",
    steps_h="Как подключить",
    steps=[("Скопируйте ссылку", "Кнопка «Скопировать ссылку» выше. Начните со списка «Основной»."),
           ("Добавьте подписку в клиент", "В приложении нажмите «+» и выберите импорт из буфера обмена или добавление подписки."),
           ("Выберите сервер", "Обновите подписку, запустите тест Real Delay и подключитесь к серверу с наименьшей задержкой.")],
    devices=[("android", "Android"), ("ios", "iPhone и iPad"), ("windows", "Windows"), ("macos", "macOS")],
    clients_note="Все клиенты бесплатные. Ссылки ведут на официальные страницы.",
    servers_h="Серверы",
    servers_p="Отдельные ключи для ручного импорта. Для ежедневного использования удобнее подписка – она обновляется сама.",
    servers_btn="Показать серверы", search="Поиск по серверу, стране или протоколу", proto_all="Все протоколы",
    empty="Нет данных по этому запросу", loading="Загрузка списка…", load_error="Не удалось загрузить список. Обновите страницу или откройте файл на GitHub.",
    page="Страница", prev="Назад", next="Дальше", found="Найдено",
    guides_h="Инструкции", guides_more="Все инструкции",
    faq_h="Частые вопросы",
    faq=[("Это действительно бесплатно?", "Да. Подписки публичные, регистрация и оплата не нужны."),
         ("Как обойти белые списки на мобильном интернете?", "Начните со списка «Основной» – он собран под белые списки и проверьте серверы через Real Delay. Состав белых списков у операторов меняется, поэтому список обновляется автоматически."),
         ("Почему сервер не подключается?", "Публичные серверы перегружаются и блокируются. Обновите подписку и выберите другой сервер – одна неудача не значит, что не работает весь список."),
         ("Безопасно ли это?", "Публичный сервер принадлежит неизвестному оператору. Не передавайте через него банковские данные и важные пароли.")],
    star_h="Сохраните VPN на будущее", star_p="Поставьте звезду на GitHub – проект останется в вашем списке, и вы не потеряете источник бесплатных ключей.", star_btn="Поставить звезду",
    stats_link="Статистика", method_link="Как проверяем",
    footer="Независимый агрегатор публичных VPN-конфигураций. Серверы принадлежат третьим лицам, доступность не гарантируется.",
    crumbs_home="Главная", toc="Содержание", back_top="Наверх",
    stats_title="Статистика подписок", stats_desc="Количество VPN-конфигураций в подписках, протоколы и время последней проверки.",
    stats_h="Статистика", stats_cols=("Список", "Конфигураций"), proto_h="Протоколы в проверенном списке",
    method_title="Как проверяются VPN-конфигурации", method_desc="Источники, TCP-проверка, лимит выборки и ограничения публичных VPN-серверов.",
    method_h="Как проверяем конфигурации",
    method_body=[
        "Каждые 2 часа GitHub Actions собирает конфигурации из открытых источников, удаляет дубликаты и повреждённые строки.",
        "Для каждого сервера проверяется, принимает ли адрес host:port TCP-соединение. До 500 таких серверов попадают в список «Проверенные».",
        "TCP-проверка не доказывает, что работает сам VPN-протокол, и выполняется с серверов GitHub, а не из сети пользователя. Скорость, приватность и работа у конкретного оператора не гарантируются.",
        "Если источник вернул слишком мало данных, обновление не публикуется – на сайте остаётся последняя корректная версия.",
    ],
    sources_h="Источники",
    notfound_title="Страница не найдена", notfound_p="Такой страницы нет. Подписка и инструкции – на главной.", notfound_btn="На главную",
),
"en": dict(
    th=("Protocol", "Server", "Name"), facts=[("{pool} configurations in the pool", "Collected from 8 open sources"), ("Updated every 2 hours", "No manual edits or stale keys"), ("{stars} stars on GitHub", "Open source and a transparent check")],
    name="English", dir="ltr", tz="UTC", tzname="UTC", readme="README.en.md",
    title="Free VPN configs – VLESS Reality, Hysteria2, Trojan subscriptions updated every 2 hours",
    description="Free public V2Ray / Xray subscriptions for censored networks: VLESS Reality, Hysteria2, Trojan, VMess, Shadowsocks. Works with v2rayNG, Hiddify, Karing and Streisand, no sign-up.",
    h1="Free VPN configs for censored networks",
    lead="Ready-to-use VLESS Reality, Hysteria2 and Trojan subscriptions for v2rayNG, Hiddify, Karing and Streisand. No sign-up, no payment, refreshed every 2 hours.",
    nav=[("sub", "Subscription"), ("connect", "How to connect"), ("servers", "Servers"), ("guides", "Guides"), ("faq", "FAQ")],
    menu_theme="Dark theme", menu_lang="Language", menu_github="GitHub",
    tabs=[("ru", "Main", "Start with this list – servers picked for allowlist-restricted networks"), ("all", "All", "Second step – if the main list has too few working servers"), ("verified", "TCP-checked", "Only servers that passed the TCP check")],
    copy="Copy link", copied="Link copied", copy_short="Copy", copied_short="Copied",
    fresh="Updated {date} at {time} {tz}. {n} servers passed the TCP check.",
    open_raw="Open file",
    steps_h="How to connect",
    steps=[("Copy the link", "Use “Copy link” above. Start with the main list."),
           ("Add the subscription to a client", "In the app, tap “+” and choose import from clipboard or add subscription."),
           ("Pick a server", "Update the subscription, run a real-delay test and connect to the server with the lowest delay.")],
    devices=[("android", "Android"), ("ios", "iPhone and iPad"), ("windows", "Windows"), ("macos", "macOS")],
    clients_note="All clients are free. Links go to official pages.",
    servers_h="Servers",
    servers_p="Single keys for manual import. For everyday use a subscription is easier – it updates itself.",
    servers_btn="Show servers", search="Search by server, country or protocol", proto_all="All protocols",
    empty="Nothing matches this search", loading="Loading the list…", load_error="Could not load the list. Reload the page or open the file on GitHub.",
    page="Page", prev="Back", next="Next", found="Found",
    guides_h="Guides", guides_more="All guides",
    faq_h="FAQ",
    faq=[("Is it really free?", "Yes. The subscriptions are public, no sign-up or payment."),
         ("Why does a server fail?", "Public servers get overloaded and blocked. Update the subscription and pick another server."),
         ("Which protocol works best against DPI?", "Usually VLESS Reality and Hysteria2. Reality looks like a regular HTTPS website, Hysteria2 runs over QUIC."),
         ("Is it safe?", "A public server belongs to an unknown operator. Do not send banking data or important passwords through it.")],
    star_h="Save it for later", star_p="Star the project on GitHub – it stays in your list, so you never lose the source of free keys.", star_btn="Star on GitHub",
    stats_link="Statistics", method_link="How we check",
    footer="Independent aggregator of public VPN configurations. Servers belong to third parties, availability is not guaranteed.",
    crumbs_home="Home", toc="Contents", back_top="Top",
    stats_title="Subscription statistics", stats_desc="Number of VPN configurations per subscription, protocols and last check time.",
    stats_h="Statistics", stats_cols=("List", "Configurations"), proto_h="Protocols in the TCP-checked list",
    method_title="How VPN configurations are checked", method_desc="Sources, TCP check, sample limit and limitations of public VPN servers.",
    method_h="How configurations are checked",
    method_body=[
        "Every 2 hours GitHub Actions collects configurations from open sources and removes duplicates and broken lines.",
        "Each server is checked for whether its host:port accepts a TCP connection. Up to 500 such servers go to the TCP-checked list.",
        "A TCP check does not prove the VPN protocol works, and it runs from GitHub servers, not from the user's network. Speed, privacy and availability in a given network are not guaranteed.",
        "If a source returns too little data, the update is not published – the last valid version stays online.",
    ],
    sources_h="Sources",
    notfound_title="Page not found", notfound_p="This page does not exist. The subscription and guides are on the home page.", notfound_btn="Home page",
),
}

# Short landings for the other languages (no partner block, no guides in that language yet).
def _short(name, dirn, tz, tzname, readme, title, description, h1, lead, nav, tabs, copy, copied, copy_short, copied_short,
           fresh, open_raw, steps_h, steps, devices, clients_note, servers_h, servers_p, servers_btn, search, proto_all,
           empty, loading, load_error, page, prev, nxt, found, faq_h, faq, star_h, star_p, star_btn, footer, notfound):
    base = dict(LANGS["en"])
    base.update(name=name, dir=dirn, tz=tz, tzname=tzname, readme=readme, title=title, description=description, h1=h1,
                lead=lead, nav=nav, tabs=tabs, copy=copy, copied=copied, copy_short=copy_short, copied_short=copied_short,
                fresh=fresh, open_raw=open_raw, steps_h=steps_h, steps=steps, devices=devices, clients_note=clients_note,
                servers_h=servers_h, servers_p=servers_p, servers_btn=servers_btn, search=search, proto_all=proto_all,
                empty=empty, loading=loading, load_error=load_error, page=page, prev=prev, next=nxt, found=found,
                faq_h=faq_h, faq=faq, star_h=star_h, star_p=star_p, star_btn=star_btn, footer=footer,
                notfound_title=notfound[0], notfound_p=notfound[1], notfound_btn=notfound[2])
    return base


LANGS["zh"] = _short(
    "中文", "ltr", "Asia/Shanghai", "北京时间", "README.zh.md",
    "免费 VPN 节点订阅 – VLESS Reality / Hysteria2 / Trojan，每 2 小时更新",
    "免费公共 V2Ray / Xray 订阅：VLESS Reality、Hysteria2、Trojan、VMess、Shadowsocks。支持 v2rayN、v2rayNG、Hiddify、Karing，无需注册。",
    "免费 VPN 节点订阅", "适用于 v2rayN、v2rayNG、Hiddify、Karing 的 VLESS Reality、Hysteria2、Trojan 订阅。无需注册和付费，每 2 小时更新。",
    [("sub", "订阅"), ("connect", "如何连接"), ("servers", "节点"), ("faq", "常见问题")],
    [("ru", "主列表", "建议从这里开始"), ("all", "全部", "第二步：主列表可用节点太少时使用"), ("verified", "已检测", "仅通过 TCP 检测的节点")],
    "复制链接", "链接已复制", "复制", "已复制",
    "{date} {time}（{tz}）更新。{n} 个节点通过 TCP 检测。", "打开文件",
    "如何连接", [("复制链接", "点击上方“复制链接”，建议先用“主列表”。"), ("导入客户端", "在客户端中点击“+”，选择从剪贴板导入或添加订阅。"), ("选择节点", "更新订阅，进行真连接延迟测试，连接延迟最低的节点。")],
    [("android", "Android"), ("ios", "iPhone / iPad"), ("windows", "Windows"), ("macos", "macOS")], "所有客户端均免费，链接指向官方页面。",
    "节点", "用于手动导入的单个节点。日常使用建议订阅，它会自动更新。", "显示节点", "按服务器、国家或协议搜索", "全部协议",
    "没有匹配的结果", "正在加载…", "加载失败，请刷新页面或在 GitHub 打开文件。", "第", "上一页", "下一页", "找到",
    "常见问题", [("真的免费吗？", "是的。订阅公开，无需注册或付费。"), ("raw.githubusercontent.com 打不开怎么办？", "使用 jsDelivr 镜像：https://cdn.jsdelivr.net/gh/aviamastersgh/vpn-free-russia@main/verified_configs.txt"), ("为什么节点会失效？", "公共节点容易拥堵或被封。更新订阅并换一个节点。")],
    "收藏以备后用", "在 GitHub 点 Star，项目会留在你的列表里，以免找不到。", "在 GitHub 点 Star",
    "公共 VPN 配置的独立聚合项目。服务器属于第三方，不保证可用性。", ("页面不存在", "该页面不存在。订阅和说明在首页。", "返回首页"))

LANGS["fa"] = _short(
    "فارسی", "rtl", "Asia/Tehran", "به وقت تهران", "README.fa.md",
    "کانفیگ رایگان V2Ray برای ایران – VLESS Reality، Hysteria2، Trojan، به‌روزرسانی هر ۲ ساعت",
    "سابسکریپشن رایگان V2Ray / Xray: VLESS Reality، Hysteria2، Trojan، VMess، Shadowsocks برای v2rayNG، Hiddify، Karing و Streisand، بدون ثبت‌نام.",
    "کانفیگ رایگان V2Ray و فیلترشکن", "سابسکریپشن آماده VLESS Reality، Hysteria2 و Trojan برای v2rayNG، Hiddify، Karing و Streisand. بدون ثبت‌نام و پرداخت، هر ۲ ساعت به‌روز می‌شود.",
    [("sub", "سابسکریپشن"), ("connect", "نحوه اتصال"), ("servers", "سرورها"), ("faq", "سوالات")],
    [("ru", "اصلی", "پیشنهاد می‌کنیم از اینجا شروع کنید"), ("all", "همه", "قدم دوم – اگر سرور کارآمد در لیست اصلی کم است"), ("verified", "تست‌شده", "فقط سرورهایی که تست TCP را رد کرده‌اند")],
    "کپی لینک", "لینک کپی شد", "کپی", "کپی شد",
    "به‌روزرسانی {date} ساعت {time} {tz}. {n} سرور تست TCP را رد کردند.", "باز کردن فایل",
    "نحوه اتصال", [("لینک را کپی کنید", "از دکمه «کپی لینک» بالا استفاده کنید. با لیست «اصلی» شروع کنید."), ("سابسکریپشن را اضافه کنید", "در برنامه «+» را بزنید و وارد کردن از کلیپ‌بورد یا افزودن سابسکریپشن را انتخاب کنید."), ("سرور را انتخاب کنید", "سابسکریپشن را آپدیت کنید، تست Real delay بگیرید و به سرور با کمترین تأخیر وصل شوید.")],
    [("android", "Android"), ("ios", "iPhone و iPad"), ("windows", "Windows"), ("macos", "macOS")], "همه کلاینت‌ها رایگان‌اند. لینک‌ها به صفحه‌های رسمی می‌روند.",
    "سرورها", "کلیدهای تکی برای وارد کردن دستی. برای استفاده روزانه سابسکریپشن راحت‌تر است چون خودش به‌روز می‌شود.", "نمایش سرورها", "جستجو بر اساس سرور، کشور یا پروتکل", "همه پروتکل‌ها",
    "نتیجه‌ای پیدا نشد", "در حال بارگذاری…", "بارگذاری نشد. صفحه را تازه کنید یا فایل را در GitHub باز کنید.", "صفحه", "قبلی", "بعدی", "پیدا شد",
    "سوالات متداول", [("واقعاً رایگان است؟", "بله. سابسکریپشن‌ها عمومی‌اند و ثبت‌نام یا پرداخت لازم نیست."), ("لینک سابسکریپشن باز نمی‌شود؟", "از آینه jsDelivr استفاده کنید یا فایل .txt را دانلود کنید و دستی وارد کنید."), ("چرا سرور وصل نمی‌شود؟", "سرورهای عمومی شلوغ یا فیلتر می‌شوند. سابسکریپشن را آپدیت کنید و سرور دیگری انتخاب کنید.")],
    "ذخیره برای بعد", "در GitHub ستاره بدهید تا پروژه در لیست شما بماند و گمش نکنید.", "ستاره در GitHub",
    "جمع‌آوری مستقل کانفیگ‌های عمومی VPN. سرورها متعلق به دیگران‌اند و دسترس‌پذیری تضمین نمی‌شود.", ("صفحه پیدا نشد", "این صفحه وجود ندارد. سابسکریپشن و راهنماها در صفحه اصلی است.", "صفحه اصلی"))

LANGS["tr"] = _short(
    "Türkçe", "ltr", "Europe/Istanbul", "TSİ", "README.tr.md",
    "Ücretsiz VPN yapılandırmaları – VLESS Reality, Hysteria2, Trojan, her 2 saatte güncellenir",
    "Ücretsiz V2Ray / Xray abonelikleri: VLESS Reality, Hysteria2, Trojan, VMess, Shadowsocks. v2rayNG, Hiddify, Karing ve Streisand ile çalışır, kayıt gerekmez.",
    "Ücretsiz VPN yapılandırmaları", "v2rayNG, Hiddify, Karing ve Streisand için hazır VLESS Reality, Hysteria2 ve Trojan abonelikleri. Kayıt ve ödeme yok, her 2 saatte güncellenir.",
    [("sub", "Abonelik"), ("connect", "Nasıl bağlanılır"), ("servers", "Sunucular"), ("faq", "SSS")],
    [("ru", "Ana liste", "Buradan başlamanızı öneririz"), ("all", "Tümü", "İkinci adım – ana listede çalışan sunucu azsa"), ("verified", "Kontrol edildi", "Yalnızca TCP kontrolünü geçen sunucular")],
    "Bağlantıyı kopyala", "Bağlantı kopyalandı", "Kopyala", "Kopyalandı",
    "{date} saat {time} {tz} güncellendi. {n} sunucu TCP kontrolünü geçti.", "Dosyayı aç",
    "Nasıl bağlanılır", [("Bağlantıyı kopyala", "Yukarıdaki “Bağlantıyı kopyala” düğmesini kullan. “Ana liste” ile başla."), ("Aboneliği istemciye ekle", "Uygulamada “+” düğmesine bas, panodan içe aktar veya abonelik ekle."), ("Sunucu seç", "Aboneliği güncelle, gerçek gecikme testi yap ve en düşük gecikmeli sunucuya bağlan.")],
    [("android", "Android"), ("ios", "iPhone ve iPad"), ("windows", "Windows"), ("macos", "macOS")], "Tüm istemciler ücretsizdir. Bağlantılar resmi sayfalara gider.",
    "Sunucular", "Elle içe aktarmak için tek tek anahtarlar. Günlük kullanım için abonelik daha kolay – kendini günceller.", "Sunucuları göster", "Sunucu, ülke veya protokole göre ara", "Tüm protokoller",
    "Bu aramaya uygun sonuç yok", "Liste yükleniyor…", "Liste yüklenemedi. Sayfayı yenile veya dosyayı GitHub'da aç.", "Sayfa", "Geri", "İleri", "Bulundu",
    "SSS", [("Gerçekten ücretsiz mi?", "Evet. Abonelikler herkese açık, kayıt veya ödeme yok."), ("Sadece DNS değiştirmek yeterli mi?", "Çoğu zaman hayır. Erişim kısıtlamalarında VPN protokolü gerekir."), ("Sunucu neden bağlanmıyor?", "Herkese açık sunucular aşırı yüklenir veya engellenir. Aboneliği güncelle ve başka bir sunucu seç.")],
    "Sonrası için kaydet", "GitHub'da yıldız ver – proje listende kalır, ücretsiz anahtarların kaynağını kaybetmezsin.", "GitHub'da yıldız ver",
    "Herkese açık VPN yapılandırmalarının bağımsız toplayıcısı. Sunucular üçüncü taraflara aittir, erişim garanti edilmez.", ("Sayfa bulunamadı", "Bu sayfa yok. Abonelik ve rehberler ana sayfada.", "Ana sayfa"))

LANGS["ar"] = _short(
    "العربية", "rtl", "Asia/Riyadh", "بتوقيت مكة", "README.ar.md",
    "إعدادات VPN مجانية – VLESS Reality و Hysteria2 و Trojan، تحديث كل ساعتين",
    "اشتراكات V2Ray / Xray مجانية: VLESS Reality و Hysteria2 و Trojan و VMess و Shadowsocks. تعمل مع v2rayNG و Hiddify و Karing و Streisand بدون تسجيل.",
    "إعدادات VPN مجانية للشبكات المقيّدة", "اشتراكات جاهزة VLESS Reality و Hysteria2 و Trojan لتطبيقات v2rayNG و Hiddify و Karing و Streisand. بدون تسجيل أو دفع، تُحدَّث كل ساعتين.",
    [("sub", "الاشتراك"), ("connect", "طريقة الاتصال"), ("servers", "الخوادم"), ("faq", "الأسئلة")],
    [("ru", "الرئيسية", "ننصح بالبدء من هنا"), ("all", "الكل", "الخطوة الثانية – إذا كانت الخوادم العاملة قليلة"), ("verified", "تم فحصها", "خوادم اجتازت فحص TCP فقط")],
    "نسخ الرابط", "تم نسخ الرابط", "نسخ", "تم النسخ",
    "آخر تحديث {date} الساعة {time} {tz}. اجتاز {n} خادماً فحص TCP.", "فتح الملف",
    "طريقة الاتصال", [("انسخ الرابط", "استخدم زر «نسخ الرابط» أعلاه. ابدأ بالقائمة «الرئيسية»."), ("أضف الاشتراك إلى العميل", "اضغط «+» في التطبيق واختر الاستيراد من الحافظة أو إضافة اشتراك."), ("اختر خادماً", "حدّث الاشتراك، وأجرِ اختبار التأخير الحقيقي، واتصل بالخادم الأقل تأخيراً.")],
    [("android", "Android"), ("ios", "iPhone و iPad"), ("windows", "Windows"), ("macos", "macOS")], "جميع العملاء مجانية. الروابط تؤدي إلى الصفحات الرسمية.",
    "الخوادم", "مفاتيح فردية للاستيراد اليدوي. للاستخدام اليومي الاشتراك أسهل لأنه يتحدّث تلقائياً.", "عرض الخوادم", "ابحث حسب الخادم أو الدولة أو البروتوكول", "كل البروتوكولات",
    "لا توجد نتائج", "جارٍ التحميل…", "تعذّر تحميل القائمة. حدّث الصفحة أو افتح الملف على GitHub.", "صفحة", "السابق", "التالي", "تم العثور على",
    "الأسئلة الشائعة", [("هل هو مجاني فعلاً؟", "نعم. الاشتراكات عامة ولا تحتاج إلى تسجيل أو دفع."), ("لماذا لا يتصل الخادم؟", "الخوادم العامة تزدحم أو تُحجب. حدّث الاشتراك واختر خادماً آخر."), ("هل هو آمن؟", "الخادم العام يملكه مشغّل مجهول. لا ترسل عبره بيانات بنكية أو كلمات مرور مهمة.")],
    "احفظه لوقت لاحق", "أضف نجمة على GitHub ليبقى المشروع في قائمتك ولا تفقد مصدر المفاتيح المجانية.", "نجمة على GitHub",
    "مجمّع مستقل لإعدادات VPN العامة. الخوادم ملك لأطراف ثالثة ولا نضمن توفرها.", ("الصفحة غير موجودة", "هذه الصفحة غير موجودة. الاشتراك والإرشادات في الصفحة الرئيسية.", "الصفحة الرئيسية"))


_EXTRA = {
    "zh": (("协议", "服务器", "名称"), [("节点池共 {pool} 个配置", "来自 8 个公开来源"), ("每 2 小时更新", "无需手动维护"), ("GitHub 上 {stars} 颗星", "开源，检测方式公开")]),
    "fa": (("پروتکل", "سرور", "نام"), [("{pool} کانفیگ در مجموعه", "از ۸ منبع عمومی"), ("به‌روزرسانی هر ۲ ساعت", "بدون ویرایش دستی"), ("{stars} ستاره در GitHub", "کد باز و روش تست شفاف")]),
    "tr": (("Protokol", "Sunucu", "Ad"), [("Havuzda {pool} yapılandırma", "8 açık kaynaktan toplanır"), ("Her 2 saatte güncellenir", "Elle düzenleme yok"), ("GitHub'da {stars} yıldız", "Açık kaynak, şeffaf kontrol")]),
    "ar": (("البروتوكول", "الخادم", "الاسم"), [("{pool} إعداد في المجموعة", "من 8 مصادر مفتوحة"), ("تحديث كل ساعتين", "بدون تعديل يدوي"), ("{stars} نجمة على GitHub", "مفتوح المصدر وطريقة فحص واضحة")]),
}
for _k, (_th, _facts) in _EXTRA.items():
    LANGS[_k]["th"] = _th
    LANGS[_k]["facts"] = _facts

_IMPORT_BTN = {'ru': 'Добавить в приложение', 'en': 'Add to app', 'zh': '导入客户端', 'fa': 'افزودن به برنامه', 'tr': 'Uygulamaya ekle', 'ar': 'أضف إلى التطبيق'}
for _k, _v in _IMPORT_BTN.items():
    LANGS[_k]['import_btn'] = _v

_AUTO = {'ru': ('Ищем установленный клиент…', 'Установленный клиент не найден. Выберите приложение ниже или скачайте его.'), 'en': ('Looking for an installed client…', 'No installed client found. Pick an app below or download one.'), 'zh': ('正在查找已安装的客户端…', '未找到已安装的客户端。请在下方选择或下载。'), 'fa': ('در حال جستجوی کلاینت نصب\u200cشده…', 'کلاینت نصب\u200cشده\u200cای پیدا نشد. یکی را از پایین انتخاب یا دانلود کنید.'), 'tr': ('Yüklü istemci aranıyor…', 'Yüklü istemci bulunamadı. Aşağıdan bir uygulama seç veya indir.'), 'ar': ('جارٍ البحث عن عميل مثبّت…', 'لم يُعثر على عميل مثبّت. اختر تطبيقاً أدناه أو نزّله.')}
for _k, (_a, _b) in _AUTO.items():
    IMPORT_TEXT[_k]['trying'] = _a
    IMPORT_TEXT[_k]['notfound'] = _b

STAR_TEXT = {'ru': {'title': 'Как поставить звезду проекту на GitHub', 'desc': 'Звезда на GitHub помогает другим найти бесплатные VPN-подписки. Как её поставить за 20 секунд.', 'h': 'Как поставить звезду', 'p': 'Звезда ставится только кнопкой на самом GitHub – ссылка не может сделать это за вас. Это бесплатно и занимает 20 секунд.', 'steps': [('Откройте репозиторий', 'Кнопка ниже откроет GitHub. Если вы не вошли, сначала появится вход – после него откроется репозиторий.'), ('Войдите или зарегистрируйтесь', 'Аккаунт GitHub бесплатный. Подойдёт вход через Google или Apple.'), ('Нажмите ★ Star', 'Кнопка справа вверху страницы репозитория, рядом с Fork. На телефоне – под названием репозитория.')], 'btn': 'Открыть GitHub', 'why': 'Чем больше звёзд, тем выше проект в поиске GitHub и Google – так его находят люди, которым он нужен.'}, 'en': {'title': 'How to star the project on GitHub', 'desc': 'A GitHub star helps others find the free VPN subscriptions. How to add one in 20 seconds.', 'h': 'How to star the project', 'p': 'A star can only be added with the button on GitHub itself – a link cannot do it for you. It is free and takes 20 seconds.', 'steps': [('Open the repository', 'The button below opens GitHub. If you are not signed in, you will see the sign-in first, then the repository.'), ('Sign in or sign up', 'A GitHub account is free. Google or Apple sign-in works.'), ('Tap ★ Star', 'Top right of the repository page, next to Fork. On a phone it is under the repository name.')], 'btn': 'Open GitHub', 'why': 'More stars move the project up in GitHub and Google search, so the people who need it can find it.'}}
for _k in ('zh', 'fa', 'tr', 'ar'):
    STAR_TEXT[_k] = STAR_TEXT['en']
