"""Everything the connect panel needs: apps, stores, icons and interface strings.

Store availability changes often. Checked on 28 December 2026: Karing is the only
free client in the Russian App Store; Happ left Google Play on 2 November 2026,
so its Android build comes straight from GitHub.
"""
_P = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
_S = {
    "spark": '<path d="M12 3.500l1.900 5.100 5.100 1.900-5.100 1.900L12 17.500l-1.900-5.100L5 10.500l5.100-1.900z"/><path d="M18.500 16v4M16.500 18h4"/>',
    "tv": '<rect x="2.500" y="6" width="19" height="12.500" rx="2"/><path d="m8.500 2.500 3.500 3.500 3.500-3.500M8 21.500h8"/>',
    "router": '<rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 16.500h.01M11 16.500h.01M17 13V8M14 5a4.500 4.500 0 0 1 6 0"/>',
    "gamepad": '<rect x="2" y="6.500" width="20" height="11" rx="5.500"/><path d="M7.500 10v4M5.500 12h4M15.500 13.500h.01M18 10.500h.01"/>',
    "qr": '<rect x="3.500" y="3.500" width="6.500" height="6.500" rx="1"/><rect x="14" y="3.500" width="6.500" height="6.500" rx="1"/><rect x="3.500" y="14" width="6.500" height="6.500" rx="1"/><path d="M14 14h2.500v2.500M20.500 14v.01M20.500 17.500v3H17M14 20.500v-1"/>',
    "heart": '<path d="M12 20s-7.500-4.600-7.500-10.200A4.300 4.300 0 0 1 12 7a4.300 4.300 0 0 1 7.500 2.800C19.500 15.400 12 20 12 20z"/>',
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "tablet": '<rect x="4.5" y="2.5" width="15" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    "monitor": '<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8.5 21h7M12 17v4"/>',
    "laptop": '<rect x="4.5" y="4.5" width="15" height="11" rx="2"/><path d="M2 19.5h20"/>',
    "power": '<path d="M12 3v8"/><path d="M7 6.3a8 8 0 1 0 10 0"/>',
    "copy": '<rect x="9" y="9" width="12" height="12" rx="2.5"/><path d="M5 15V5.5A2.5 2.5 0 0 1 7.500 3H15"/>',
    "check": '<path d="m5 12.500 4.500 4.500L19 7.500"/>',
    "download": '<path d="M12 3.500v11m0 0-4.200-4.200M12 14.500l4.200-4.200M4.500 20h15"/>',
    "chev": '<path d="m9 6 6 6-6 6"/>', "ext": '<path d="M7 17 17 7M8.500 7H17v8.500"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>', "close": '<path d="m6 6 12 12M18 6 6 18"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.800-3.800"/>',
    "sliders": '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.300-4L4 9"/><path d="M4 4.500V9h4.500M4 13a8 8 0 0 0 14.300 4L20 15"/><path d="M20 19.500V15h-4.500"/>',
    "gauge": '<path d="M4.200 18a9 9 0 1 1 15.600 0"/><path d="m12 14 4-5"/><circle cx="12" cy="14" r="1.200"/>',
    "wifi": '<path d="M2.500 9a14 14 0 0 1 19 0M5.800 12.600a9 9 0 0 1 12.400 0M9 16.100a4.500 4.500 0 0 1 6 0"/><path d="M12 19.500h.01"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11M4.500 6h.01M4.500 12h.01M4.500 18h.01"/>',
    "alert": '<path d="M12 3.500 2.500 20h19z"/><path d="M12 10v4.500M12 17.300h.01"/>',
    "lock": '<rect x="4.500" y="10.500" width="15" height="10.500" rx="2.500"/><path d="M8 10.500V7.500a4 4 0 0 1 8 0v3"/>',
    "code": '<path d="m8.500 7-5 5 5 5M15.500 7l5 5-5 5"/>', "book": '<path d="M4 5.500A2.500 2.500 0 0 1 6.500 3H20v15H6.500A2.500 2.500 0 0 0 4 20.500z"/><path d="M4 20.500A2.500 2.500 0 0 0 6.500 21H20v-3"/>',
    "link": '<path d="M10 14a4.500 4.500 0 0 0 6.400 0l3.200-3.200a4.500 4.500 0 0 0-6.400-6.400L12 5.600"/><path d="M14 10a4.500 4.500 0 0 0-6.400 0l-3.200 3.200a4.500 4.500 0 0 0 6.400 6.400l1.200-1.200"/>',
    "send": '<path d="M21 4 3 11l6.500 2.500L12 20z"/><path d="M21 4 9.500 13.500"/>', "server": '<rect x="3.500" y="4" width="17" height="7" rx="2"/><rect x="3.500" y="13" width="17" height="7" rx="2"/><path d="M7.500 7.500h.01M7.500 16.500h.01"/>',
    "moon": '<path d="M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500z"/>', "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.200 3 14.800 0 18M12 3c-3 3.200-3 14.800 0 18"/>',
}
ICONS = {k: _P + v + "</svg>" for k, v in _S.items()}
ICONS["star"] = '<svg class="i" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2.800 2.800 5.700 6.300.9-4.600 4.400 1.100 6.300L12 17.100l-5.600 3 1.100-6.300L2.900 9.400l6.300-.9z"/></svg>'
ICONS["tg"] = '<svg class="i" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.400 4.300 2.900 11.400c-1.300.5-1.200 1.200-.2 1.500l4.700 1.500 1.800 5.600c.2.6.4.8.9.8.4 0 .6-.2.9-.5l2.300-2.200 4.800 3.500c.9.5 1.500.2 1.700-.8l3.100-14.600c.3-1.300-.5-1.900-1.500-1.400zM9.200 14.100l8.600-5.400c.4-.3.8-.1.5.2l-7.100 6.400-.3 3.100z"/></svg>'
ICONS["github"] = '<svg class="i" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.200 19.500c.5.1.7-.2.7-.5v-1.700c-2.800.6-3.400-1.300-3.400-1.300-.5-1.200-1.100-1.500-1.100-1.500-.9-.6.1-.6.1-.6 1 .1 1.500 1 1.500 1 .9 1.500 2.300 1.100 2.900.8.1-.6.4-1.100.6-1.300-2.200-.3-4.600-1.100-4.600-5 0-1.100.4-2 1-2.700-.1-.3-.4-1.300.1-2.700 0 0 .8-.3 2.800 1a9.600 9.600 0 0 1 5 0c1.900-1.300 2.800-1 2.800-1 .5 1.400.2 2.400.1 2.700.6.7 1 1.600 1 2.700 0 3.900-2.400 4.700-4.600 5 .4.3.7.9.7 1.900V21c0 .3.200.6.7.5A10 10 0 0 0 12 2z"/></svg>'
DEVICE_ICON = {"android": "phone", "ios": "tablet", "windows": "monitor", "macos": "laptop"}

# app -> tile colour, used only when site/assets/apps/ has no icon for the app.
APPS = {"Happ": "#2457F5", "Karing": "#0E9F6E", "Hiddify": "#7C3AED", "INCY": "#0B7285", "v2rayNG": "#C2410C", "v2rayN": "#C2410C", "Streisand": "#BE185D", "v2Box": "#475467"}
_GH = "https://github.com/"
# device -> [(app, download url, note key)]; the first one is recommended
PANEL = {
    "android": [("Happ", _GH + "Happ-proxy/happ-android/releases/latest/download/Happ.apk", "apk"), ("Hiddify", "https://play.google.com/store/apps/details?id=app.hiddify.com", "gplay"),
                ("INCY", "https://incy.cc/", "site"), ("v2rayNG", _GH + "2dust/v2rayNG/releases/latest", "github"), ("Karing", _GH + "KaringX/karing/releases/latest", "github")],
    "ios": [("Karing", "https://apps.apple.com/app/karing/id6472431552", "store_ru"), ("Happ", "https://apps.apple.com/app/id6504287215", "store_foreign"), ("INCY", "https://apps.apple.com/us/app/incy/id6756943388", "store_foreign"),
            ("Streisand", "https://apps.apple.com/app/id6450534064", "store_foreign"), ("v2Box", "https://apps.apple.com/app/id6446814690", "store_foreign")],
    "windows": [("Happ", _GH + "Happ-proxy/happ-desktop/releases/latest", "github"), ("Hiddify", _GH + "hiddify/hiddify-app/releases/latest", "github"), ("v2rayN", _GH + "2dust/v2rayN/releases/latest", "github"), ("Karing", _GH + "KaringX/karing/releases/latest", "github")],
    "macos": [("Happ", _GH + "Happ-proxy/happ-desktop/releases/latest", "github"), ("Hiddify", _GH + "hiddify/hiddify-app/releases/latest", "github"), ("Karing", _GH + "KaringX/karing/releases/latest", "github"), ("v2rayN", _GH + "2dust/v2rayN/releases/latest", "github"),
              ("INCY", _GH + "INCY-DEV/incy-platforms#desktop", "early")],
}


def panel_for(lang):
    """Outside Russia the App Store limits differ, so the note only names the store."""
    if lang == "ru":
        return PANEL
    out = {d: [(a, u, "appstore" if n.startswith("store_") else n) for a, u, n in v] for d, v in PANEL.items()}
    out["ios"].sort(key=lambda x: x[0] != "Happ")
    return out


UI = {
    "ru": dict(qr='QR-код для другого телефона', qr_p='Сканируйте в VPN-приложении: «+», затем сканер QR. Обычная камера покажет только текст.', qr_alt='QR-код списка',
        connect="Добавить в {app}", inst="Установите {app}", inst_p="Приложение не открылось. Если его ещё нет, скачайте и установите, потом вернитесь сюда и нажмите «Добавить» ещё раз.", inst_get="Скачать {app}", inst_retry="Уже установлено – открыть", close="Закрыть", bar="Перейти к подключению", connect_p="Откроется {app} и предложит добавить подписку. После этого включите VPN в самом приложении.", copy="Скопировать ссылку", copy_p="Скопируйте ссылку и добавьте её в {app} как новую подписку.",
        get="Скачать", rec="Рекомендуем", other="Другое приложение", need="Приложения ещё нет?", lists="Выбрать другой список или зеркало", miss="Не удалось подтвердить, что {app} открылся", miss_p="Откройте его вручную. Если приложения ещё нет, скачайте его и нажмите кнопку снова.",
        failed="Не удалось скопировать. Выделите ссылку ниже и скопируйте вручную.", device="Ваше устройство", updated="Список проверен", stale="Список давно не проверялся", pool="сервер в общем списке|сервера в общем списке|серверов в общем списке", probe="Через каждый проверенный сервер мы открываем страницу. Скорость в вашей сети покажет только приложение.", inside="Протоколы в подборке",
        notes=dict(apk="Файл APK с GitHub разработчика", gplay="Google Play", github="GitHub разработчика", early="GitHub разработчика, ранняя версия", site="Сайт разработчика", store_ru="Бесплатно в российском App Store", store_foreign="Нужен Apple ID другой страны", appstore="App Store"),
        nav=[("connect", "Подключить"), ("guides", "Инструкции"), ("fix", "Не работает?"), ("faq", "Вопросы")], steps_h="Три шага до подключения",
        steps=[("download", "Установите приложение", "Сайт сам определит устройство и предложит то, что сейчас можно скачать."), ("link", "Добавьте подписку", "Одна кнопка вместо ручной настройки. Не сработала – скопируйте ссылку."), ("gauge", "Выберите быстрый сервер", "Запустите проверку задержки и подключитесь к серверу с наименьшим числом.")],
        fix_h="VPN не подключается?", fix=[("refresh", "Обновите подписку", "Публичные серверы живут недолго. Обновление внутри приложения подтянет свежие."), ("gauge", "Проверьте реальную задержку", "Обычный TCP-пинг обманчив. Нужен тест Real Delay, или «Реальная задержка»."), ("wifi", "Мобильный интернет не пускает", "Оставьте «Основной» список: он собран под белые списки операторов."), ("list", "Рабочих серверов мало", "Возьмите список «Все» – там намного больше адресов.")],
        fix_more="Разобрать проблему по шагам", rescue_h="Добавили, а не подключается?", rescue_p="Бесплатные серверы общие и часто перегружены. Если нужен VPN на каждый день, возьмите стабильный.", rescue_btn="Получить стабильный VPN", rescue_ad="Партнёрский сервис в Telegram", bot_h="VPN часто отключается?", bot_p="Готовый VPN в Telegram-боте: серверы не нужно искать и менять вручную. Есть бесплатный пробный период.", bot_ad="Партнёрский сервис. Срок пробного периода и цены – в боте.", bot_top="VPN в Telegram",
        guides_h="Инструкции", servers_h="Отдельные серверы", servers_p="Для ручного импорта одного ключа. Подписка удобнее: она обновляется сама.", lead="Подписка с серверами VLESS Reality, Hysteria2 и Trojan. Без регистрации и оплаты.", list_word="Список"),
    "en": dict(qr='QR code for another phone', qr_p='Scan it inside the VPN app: “+”, then the QR scanner. A regular camera will only show text.', qr_alt='QR code of the list',
        connect="Add to {app}", inst="Install {app}", inst_p="The app did not open. If you do not have it yet, download and install it, then come back and press “Add” again.", inst_get="Download {app}", inst_retry="Already installed – open", close="Close", bar="Go to setup", connect_p="{app} opens and offers to add the subscription. Then turn the VPN on in the app itself.", copy="Copy link", copy_p="Copy the link and add it to {app} as a new subscription.",
        get="Download", rec="Recommended", other="Another app", need="No app yet?", lists="Choose another list or mirror", miss="Could not confirm that {app} opened", miss_p="Open it yourself. If you do not have the app yet, download it and press the button again.",
        failed="Could not copy. Select the link below and copy it manually.", device="Your device", updated="List checked", stale="The list has not been updated for a while", pool="servers in the collection", probe="We load a page through every tested server. Speed and access from your network are only visible in the app.", inside="Protocols in the collection",
        notes=dict(apk="APK from the developer's GitHub", gplay="Google Play", github="Developer's GitHub", early="Developer's GitHub, early version", site="Developer's website", appstore="App Store"),
        nav=[("connect", "Connect"), ("guides", "Guides"), ("fix", "Not working?"), ("faq", "FAQ")], steps_h="Three steps to connect",
        steps=[("download", "Install the app", "The site detects your device and suggests an app you can download."), ("link", "Add the subscription", "One button instead of manual setup. If it fails, copy the link."), ("gauge", "Pick a fast server", "Run a delay test and connect to the server with the lowest number.")],
        fix_h="VPN does not connect?", fix=[("refresh", "Update the subscription", "Public servers do not live long. An update inside the app brings fresh ones."), ("gauge", "Check the real delay", "A plain TCP ping is misleading. Use the real-delay test."), ("wifi", "Mobile data is restricted", "In Russia take the “Russia” list: it is collected for mobile allowlists. Elsewhere try another protocol."), ("list", "Too few working servers", "Take the full list, it has far more addresses.")],
        fix_more="Step-by-step troubleshooting", guides_h="Guides", servers_h="Single servers", servers_p="For importing one key by hand. A subscription is easier: it updates itself.", lead="Free V2Ray / Xray subscription: VLESS Reality, Hysteria2, Trojan. No sign-up, no payment.", list_word="List"),
    "zh": dict(qr='用其他手机扫描二维码', qr_p='请在 VPN 应用内扫描：点击“+”，再选择扫描二维码。普通相机只会显示文本。', qr_alt='列表二维码',
        connect="添加到 {app}", inst="安装 {app}", inst_p="应用未打开。如果尚未安装，请先下载并安装，然后返回此页再次点击“添加”。", inst_get="下载 {app}", inst_retry="已安装，直接打开", close="关闭", bar="前往设置", connect_p="{app} 会打开并提示添加订阅，然后在应用中开启 VPN。", copy="复制链接", copy_p="复制链接，并在 {app} 中添加为新订阅。", get="下载", rec="推荐", other="其他应用", need="还没有应用？", lists="选择其他列表或镜像",
        miss="无法确认 {app} 是否已打开", miss_p="请手动打开。如果尚未安装，请先下载再点击按钮。", failed="复制失败，请选中下方链接手动复制。", device="您的设备", updated="列表检查于", stale="列表已有一段时间未更新", pool="个节点", probe="我们会通过每个已测试节点真实打开网页。速度以及在您网络中的可用性需在应用中确认。", inside="协议分布",
        notes=dict(apk="开发者 GitHub 的 APK", gplay="Google Play", github="开发者 GitHub", early="开发者 GitHub，早期版本", site="开发者网站", appstore="App Store"), nav=[("connect", "连接"), ("guides", "教程"), ("fix", "无法连接？"), ("faq", "常见问题")], steps_h="三步连接",
        steps=[("download", "安装应用", "网站会识别您的设备并推荐可下载的应用。"), ("link", "添加订阅", "一键完成。若无反应，请复制链接。"), ("gauge", "选择快速节点", "测试延迟，连接数值最低的节点。")],
        fix_h="无法连接？", fix=[("refresh", "更新订阅", "公共节点寿命较短，在应用内更新即可获取新节点。"), ("gauge", "测试真连接延迟", "普通 TCP 延迟并不可靠。"), ("wifi", "移动网络受限", "请换用其他协议的节点。"), ("list", "可用节点太少", "请使用“全部”列表。")], fix_more="逐步排查",
        guides_h="教程", servers_h="单个节点", servers_p="用于手动导入单个节点。订阅会自动更新，更方便。", lead="免费 V2Ray / Xray 订阅：VLESS Reality、Hysteria2、Trojan。无需注册和付费。", list_word="列表"),
    "fa": dict(qr='کد QR برای گوشی دیگر', qr_p='آن را داخل برنامه VPN اسکن کنید: «+» و سپس اسکن QR. دوربین معمولی فقط متن نشان می\u200cدهد.', qr_alt='کد QR لیست',
        connect="افزودن به {app}", inst="{app} را نصب کنید", inst_p="برنامه باز نشد. اگر آن را ندارید، دانلود و نصب کنید، سپس به این صفحه برگردید و دوباره «افزودن» را بزنید.", inst_get="دانلود {app}", inst_retry="نصب است، باز کن", close="بستن", bar="رفتن به راه‌اندازی", connect_p="{app} باز می‌شود و افزودن سابسکریپشن را پیشنهاد می‌دهد. سپس VPN را در خود برنامه روشن کنید.", copy="کپی لینک", copy_p="لینک را کپی کنید و در {app} به‌عنوان سابسکریپشن جدید اضافه کنید.", get="دانلود", rec="پیشنهادی", other="برنامه دیگر", need="برنامه را ندارید؟", lists="انتخاب لیست یا آینه دیگر",
        miss="باز شدن {app} تأیید نشد", miss_p="خودتان آن را باز کنید. اگر برنامه را ندارید، دانلود کنید و دوباره دکمه را بزنید.", failed="کپی نشد. لینک زیر را انتخاب و دستی کپی کنید.", device="دستگاه شما", updated="بررسی لیست:", stale="لیست مدتی به‌روز نشده است", pool="سرور در مجموعه", probe="از طریق هر سرور تست‌شده یک صفحه واقعی باز می‌کنیم. سرعت و دسترسی از شبکه شما در برنامه مشخص می‌شود.", inside="پروتکل‌های مجموعه",
        notes=dict(apk="فایل APK از GitHub سازنده", gplay="Google Play", github="GitHub سازنده", early="GitHub سازنده، نسخه اولیه", site="سایت سازنده", appstore="App Store"), nav=[("connect", "اتصال"), ("guides", "راهنما"), ("fix", "وصل نمی‌شود؟"), ("faq", "پرسش‌ها")], steps_h="سه قدم تا اتصال",
        steps=[("download", "برنامه را نصب کنید", "سایت دستگاه شما را تشخیص می‌دهد و برنامه مناسب را پیشنهاد می‌کند."), ("link", "سابسکریپشن را اضافه کنید", "با یک دکمه. اگر کار نکرد، لینک را کپی کنید."), ("gauge", "سرور سریع را انتخاب کنید", "تست تأخیر بگیرید و به کمترین عدد وصل شوید.")],
        fix_h="VPN وصل نمی‌شود؟", fix=[("refresh", "سابسکریپشن را به‌روز کنید", "سرورهای عمومی عمر کوتاهی دارند."), ("gauge", "تأخیر واقعی را بسنجید", "پینگ TCP کافی نیست."), ("wifi", "اینترنت موبایل محدود است", "سروری با پروتکل دیگر را امتحان کنید."), ("list", "سرور سالم کم است", "لیست «همه» را انتخاب کنید.")], fix_more="رفع مشکل قدم‌به‌قدم",
        guides_h="راهنما", servers_h="سرورهای تکی", servers_p="برای وارد کردن دستی یک کلید. سابسکریپشن خودش به‌روز می‌شود.", lead="سابسکریپشن رایگان V2Ray / Xray: VLESS Reality، Hysteria2 و Trojan. بدون ثبت‌نام و پرداخت.", list_word="لیست"),
    "tr": dict(qr='Başka bir telefon için QR kod', qr_p='VPN uygulamasının içinden tarayın: “+”, ardından QR tarayıcı. Normal kamera yalnızca metin gösterir.', qr_alt='Liste QR kodu',
        connect="{app} uygulamasına ekle", inst="{app} uygulamasını yükleyin", inst_p="Uygulama açılmadı. Henüz yoksa indirip yükleyin, sonra bu sayfaya dönüp ekleme düğmesine tekrar basın.", inst_get="{app} indir", inst_retry="Zaten yüklü, aç", close="Kapat", bar="Kuruluma git", connect_p="{app} açılır ve aboneliği eklemeyi önerir. Sonra VPN'i uygulamanın içinde açın.", copy="Bağlantıyı kopyala", copy_p="Bağlantıyı kopyalayıp {app} içinde yeni abonelik olarak ekleyin.", get="İndir", rec="Önerilen", other="Başka uygulama", need="Uygulama yok mu?", lists="Başka liste veya yansı seç",
        miss="{app} açıldı mı, doğrulanamadı", miss_p="Uygulamayı kendiniz açın. Henüz yoksa indirip düğmeye tekrar basın.", failed="Kopyalanamadı. Aşağıdaki bağlantıyı seçip elle kopyalayın.", device="Cihazınız", updated="Liste kontrolü:", stale="Liste bir süredir güncellenmedi", pool="sunucu", probe="Test edilen her sunucu üzerinden gerçek bir sayfa açıyoruz. Hız ve ağınızdan erişim uygulamada görünür.", inside="Protokoller",
        notes=dict(apk="Geliştiricinin GitHub APK'sı", gplay="Google Play", github="Geliştiricinin GitHub'ı", early="Geliştiricinin GitHub'ı, erken sürüm", site="Geliştiricinin sitesi", appstore="App Store"), nav=[("connect", "Bağlan"), ("guides", "Kılavuzlar"), ("fix", "Çalışmıyor mu?"), ("faq", "SSS")], steps_h="Üç adımda bağlanın",
        steps=[("download", "Uygulamayı yükleyin", "Site cihazınızı tanır ve indirilebilir bir uygulama önerir."), ("link", "Aboneliği ekleyin", "Tek düğme. Olmazsa bağlantıyı kopyalayın."), ("gauge", "Hızlı sunucuyu seçin", "Gecikme testi yapıp en düşük değere bağlanın.")],
        fix_h="VPN bağlanmıyor mu?", fix=[("refresh", "Aboneliği güncelleyin", "Herkese açık sunucular kısa ömürlüdür."), ("gauge", "Gerçek gecikmeyi ölçün", "Basit TCP ping yanıltıcıdır."), ("wifi", "Mobil internet kısıtlı", "Başka protokollü bir sunucu deneyin."), ("list", "Çalışan sunucu az", "“Tümü” listesini seçin.")], fix_more="Adım adım sorun giderme",
        guides_h="Kılavuzlar", servers_h="Tek sunucular", servers_p="Tek bir anahtarı elle eklemek için. Abonelik kendisi güncellenir.", lead="Ücretsiz V2Ray / Xray aboneliği: VLESS Reality, Hysteria2, Trojan. Kayıt ve ödeme yok.", list_word="Liste"),
    "ar": dict(qr='رمز QR لهاتف آخر', qr_p='امسحه من داخل تطبيق VPN: «+» ثم ماسح QR. الكاميرا العادية ستعرض نصاً فقط.', qr_alt='رمز QR للقائمة',
        connect="أضف إلى {app}", inst="ثبّت {app}", inst_p="لم يُفتح التطبيق. إن لم يكن لديك فنزّله وثبّته، ثم عُد إلى هذه الصفحة واضغط زر الإضافة مرة أخرى.", inst_get="تنزيل {app}", inst_retry="مثبّت بالفعل، افتحه", close="إغلاق", bar="انتقل إلى الإعداد", connect_p="سيفتح {app} ويعرض إضافة الاشتراك. بعدها شغّل VPN من داخل التطبيق.", copy="نسخ الرابط", copy_p="انسخ الرابط وأضفه في {app} كاشتراك جديد.", get="تنزيل", rec="موصى به", other="تطبيق آخر", need="لا يوجد تطبيق؟", lists="اختر قائمة أو مرآة أخرى",
        miss="تعذّر التأكد من فتح {app}", miss_p="افتحه بنفسك. إن لم يكن لديك التطبيق فنزّله ثم اضغط الزر مرة أخرى.", failed="تعذر النسخ. حدد الرابط أدناه وانسخه يدوياً.", device="جهازك", updated="فُحصت القائمة", stale="لم تُحدَّث القائمة منذ فترة", pool="خادم في المجموعة", probe="نفتح صفحة فعلية عبر كل خادم تم اختباره. السرعة والوصول من شبكتك يظهران في التطبيق.", inside="البروتوكولات",
        notes=dict(apk="ملف APK من GitHub المطوّر", gplay="Google Play", github="GitHub المطوّر", early="GitHub المطوّر، إصدار مبكر", site="موقع المطوّر", appstore="App Store"), nav=[("connect", "اتصال"), ("guides", "الأدلة"), ("fix", "لا يعمل؟"), ("faq", "أسئلة")], steps_h="ثلاث خطوات للاتصال",
        steps=[("download", "ثبّت التطبيق", "يتعرف الموقع على جهازك ويقترح تطبيقاً متاحاً."), ("link", "أضف الاشتراك", "زر واحد. إن لم يعمل فانسخ الرابط."), ("gauge", "اختر خادماً سريعاً", "أجرِ اختبار التأخير واتصل بأقل رقم.")],
        fix_h="لا يتصل VPN؟", fix=[("refresh", "حدّث الاشتراك", "الخوادم العامة قصيرة العمر."), ("gauge", "اختبر التأخير الحقيقي", "اختبار TCP وحده مضلل."), ("wifi", "إنترنت الهاتف مقيّد", "جرّب خادماً ببروتوكول آخر."), ("list", "الخوادم العاملة قليلة", "اختر قائمة «الكل».")], fix_more="حل المشكلة خطوة بخطوة",
        guides_h="الأدلة", servers_h="خوادم منفردة", servers_p="لاستيراد مفتاح واحد يدوياً. الاشتراك يتحدّث تلقائياً.", lead="اشتراك V2Ray / Xray مجاني: VLESS Reality و Hysteria2 و Trojan. بدون تسجيل أو دفع.", list_word="القائمة"),
}
# titles for the queries people already find the site by
SEO = {
    "ru": ("Бесплатный VPN для России – VLESS конфиги, белые списки", "Бесплатная VPN-подписка с GitHub для Happ, v2rayNG, Karing и Hiddify: VLESS конфиги, обход белых списков и блокировок. Без регистрации, обновляется каждые 2 часа."),
    "en": ("Free V2Ray configs – tested VLESS subscription from GitHub", "Free V2Ray and VLESS Reality configs, Hysteria2 and Trojan in one subscription for v2rayN, v2rayNG, Hiddify and Karing. Servers are tested every 2 hours, no sign-up."),
    "zh": ("免费节点订阅 – 免费 V2Ray / VLESS 翻墙节点，每 2 小时更新", "免费节点与 V2Ray 订阅链接：VLESS Reality、Hysteria2、Trojan，真实测试后发布。支持 v2rayN、v2rayNG、Hiddify、Karing，科学上网无需注册。"),
    "fa": ("کانفیگ رایگان V2Ray برای ایران – فیلترشکن VLESS", "کانفیگ رایگان v2ray و فیلترشکن برای ایران: VLESS Reality، Hysteria2 و Trojan با لینک سابسکریپشن برای v2rayNG، Hiddify و Karing. هر ۲ ساعت تست و به‌روز می‌شود."),
    "tr": ("Ücretsiz VPN Türkiye – Discord ve engelli siteler için", "Türkiye için ücretsiz VPN: VLESS Reality, Hysteria2 ve Trojan sunucuları. Discord ve erişim engelli siteler için v2rayNG, Hiddify, Karing ile çalışır. Kayıt yok."),
    "ar": ("VPN مجاني للإمارات والسعودية ومصر – إعدادات VLESS", "VPN مجاني بدون تسجيل: خوادم VLESS Reality و Hysteria2 و Trojan للمواقع والمكالمات المحجوبة. يعمل مع v2rayNG و Hiddify و Karing، ويُحدَّث كل ساعتين."),
}
