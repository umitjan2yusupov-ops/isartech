# -*- coding: utf-8 -*-
"""Все данные бота Isartech: контакты, доставка, каталог, тексты.
Меняйте значения здесь — в bot.py ничего трогать не нужно.
ВАЖНО: товары и цены ниже — ПРИМЕР. Замените на реальные.
"""

COMPANY = "Isartech"
CITY = {"ru": "Сокин", "uz": "Sokin", "en": "Sokin"}

PHONE = "+998 99 113 23 45"
TELEGRAM_CONTACT = "@Sardor_abiii | @iSarTech"
ADDRESS = {
    "ru": "Сокин, 6/4",
    "uz": "Sokin, 6/4",
    "en": "Sokin, 6/4",
}
WORK_HOURS = {
    "ru": "Пн–Сб: 09:00–19:00, Вс — выходной",
    "uz": "Du–Sha: 09:00–19:00, Yak — dam olish kuni",
    "en": "Mon–Sat: 09:00–19:00, Sun — closed",
}
# Координаты для отправки геолокации (None — не отправлять)
LOCATION = None  # например (39.6542, 66.9597)

# Доставка (сум)
DELIVERY_FEE = 20_000          # стоимость курьера по Сокину
FREE_DELIVERY_FROM = 500_000   # бесплатно от этой суммы
DELIVERY_TIME = {"ru": "1–2 часа по Сокину, 1–2 дня по району",
                 "uz": "Sokin bo'ylab 1–2 soat, tuman bo'ylab 1–2 kun",
                 "en": "1–2 hours within Sokin, 1–2 days across the district"}

LANGS = {"ru": "🇷🇺 Русский", "uz": "🇺🇿 O'zbekcha", "en": "🇬🇧 English"}

# ---------------- КАТАЛОГ ----------------
# iPhone: реальные цены в USD (прайс от 26.10.2026). Остальное — ПРИМЕР, цены условные в сумах.
# Для цены в долларах у товара есть поле "cur": "USD" (без него — сумы).
CATEGORIES = {
    "phones": {"ru": "📱 iPhone 18 Pro / Pro Max", "uz": "📱 iPhone 18 Pro / Pro Max", "en": "📱 iPhone 18 Pro / Pro Max"},
    "watch": {"ru": "⌚ Умные часы", "uz": "⌚ Aqlli soatlar", "en": "⌚ Smart watches"},
    "case": {"ru": "📱 Чехлы и стёкла", "uz": "📱 G'iloflar va oynalar", "en": "📱 Cases & screen glass"},
    "power": {"ru": "🔋 Пауэрбанки", "uz": "🔋 Powerbanklar", "en": "🔋 Power banks"},
    "charge": {"ru": "🔌 Зарядки и кабели", "uz": "🔌 Zaryadkalar va kabellar", "en": "🔌 Chargers & cables"},
    "audio": {"ru": "🎧 Наушники", "uz": "🎧 Quloqchinlar", "en": "🎧 Headphones"},
    "blog": {"ru": "🎙 Для блогеров", "uz": "🎙 Blogerlar uchun", "en": "🎙 For creators"},
}

PRODUCTS = [
    # --- iPhone (USD) ---
    {"id": "i1", "cat": "phones", "price": 1650, "cur": "USD",
     "name": {"ru": "iPhone 18 Pro 256GB Burgundy", "uz": "iPhone 18 Pro 256GB Burgundy", "en": "iPhone 18 Pro 256GB Burgundy"},
     "desc": {"ru": "Новая партия. Цена от 26.10.2026, актуальность уточняйте у менеджера.", "uz": "Yangi partiya. Narx 26.10.2026 holatiga, dolzarbligini menejerdan aniqlang.", "en": "New batch. Price as of 26.10.2026, confirm availability with the manager."}},
    {"id": "i2", "cat": "phones", "price": 1650, "cur": "USD",
     "name": {"ru": "iPhone 18 Pro 256GB Glacier", "uz": "iPhone 18 Pro 256GB Glacier", "en": "iPhone 18 Pro 256GB Glacier"},
     "desc": {"ru": "Новая партия. Цена от 26.10.2026, актуальность уточняйте у менеджера.", "uz": "Yangi partiya. Narx 26.10.2026 holatiga, dolzarbligini menejerdan aniqlang.", "en": "New batch. Price as of 26.10.2026, confirm availability with the manager."}},
    {"id": "i3", "cat": "phones", "price": 1650, "cur": "USD",
     "name": {"ru": "iPhone 18 Pro 256GB Black", "uz": "iPhone 18 Pro 256GB Black", "en": "iPhone 18 Pro 256GB Black"},
     "desc": {"ru": "Новая партия. Цена от 26.10.2026, актуальность уточняйте у менеджера.", "uz": "Yangi partiya. Narx 26.10.2026 holatiga, dolzarbligini menejerdan aniqlang.", "en": "New batch. Price as of 26.10.2026, confirm availability with the manager."}},
    {"id": "i4", "cat": "phones", "price": 1650, "cur": "USD",
     "name": {"ru": "iPhone 18 Pro 256GB Silver", "uz": "iPhone 18 Pro 256GB Silver", "en": "iPhone 18 Pro 256GB Silver"},
     "desc": {"ru": "Новая партия. Цена от 26.10.2026, актуальность уточняйте у менеджера.", "uz": "Yangi partiya. Narx 26.10.2026 holatiga, dolzarbligini menejerdan aniqlang.", "en": "New batch. Price as of 26.10.2026, confirm availability with the manager."}},
    {"id": "i5", "cat": "phones", "price": 1780, "cur": "USD",
     "name": {"ru": "iPhone 18 Pro Max 256GB Burgundy", "uz": "iPhone 18 Pro Max 256GB Burgundy", "en": "iPhone 18 Pro Max 256GB Burgundy"},
     "desc": {"ru": "Новая партия. Цена от 26.10.2026, актуальность уточняйте у менеджера.", "uz": "Yangi partiya. Narx 26.10.2026 holatiga, dolzarbligini menejerdan aniqlang.", "en": "New batch. Price as of 26.10.2026, confirm availability with the manager."}},
    {"id": "i6", "cat": "phones", "price": 1780, "cur": "USD",
     "name": {"ru": "iPhone 18 Pro Max 256GB Glacier", "uz": "iPhone 18 Pro Max 256GB Glacier", "en": "iPhone 18 Pro Max 256GB Glacier"},
     "desc": {"ru": "Новая партия. Цена от 26.10.2026, актуальность уточняйте у менеджера.", "uz": "Yangi partiya. Narx 26.10.2026 holatiga, dolzarbligini menejerdan aniqlang.", "en": "New batch. Price as of 26.10.2026, confirm availability with the manager."}},
    {"id": "i7", "cat": "phones", "price": 1780, "cur": "USD",
     "name": {"ru": "iPhone 18 Pro Max 256GB Black", "uz": "iPhone 18 Pro Max 256GB Black", "en": "iPhone 18 Pro Max 256GB Black"},
     "desc": {"ru": "Новая партия. Цена от 26.10.2026, актуальность уточняйте у менеджера.", "uz": "Yangi partiya. Narx 26.10.2026 holatiga, dolzarbligini menejerdan aniqlang.", "en": "New batch. Price as of 26.10.2026, confirm availability with the manager."}},
    {"id": "i8", "cat": "phones", "price": 1780, "cur": "USD",
     "name": {"ru": "iPhone 18 Pro Max 256GB Silver", "uz": "iPhone 18 Pro Max 256GB Silver", "en": "iPhone 18 Pro Max 256GB Silver"},
     "desc": {"ru": "Новая партия. Цена от 26.10.2026, актуальность уточняйте у менеджера.", "uz": "Yangi partiya. Narx 26.10.2026 holatiga, dolzarbligini menejerdan aniqlang.", "en": "New batch. Price as of 26.10.2026, confirm availability with the manager."}},
    # --- Аксессуары (цены условные, сумы) ---
    # --- Умные часы ---
    {"id": "w1", "cat": "watch", "price": 3_800_000,
     "name": {"ru": "Apple Watch SE", "uz": "Apple Watch SE", "en": "Apple Watch SE"},
     "desc": {"ru": "Умные часы, 40/44 мм. Уточняйте наличие цветов.", "uz": "Aqlli soat, 40/44 mm. Ranglar mavjudligini so'rang.", "en": "Smart watch, 40/44 mm. Ask about available colors."}},
    {"id": "w2", "cat": "watch", "price": 6_500_000,
     "name": {"ru": "Apple Watch Series", "uz": "Apple Watch Series", "en": "Apple Watch Series"},
     "desc": {"ru": "Новая серия, GPS. Модель уточняйте у менеджера.", "uz": "Yangi seriya, GPS. Modelni menejerdan so'rang.", "en": "Latest series, GPS. Ask the manager for the model."}},
    {"id": "w3", "cat": "watch", "price": 120_000,
     "name": {"ru": "Ремешок для часов", "uz": "Soat tasmasi", "en": "Watch strap"},
     "desc": {"ru": "Силикон, много цветов.", "uz": "Silikon, ko'p ranglar.", "en": "Silicone, many colors."}},
    # --- Чехлы и стёкла ---
    {"id": "c1", "cat": "case", "price": 90_000,
     "name": {"ru": "Чехол силиконовый", "uz": "Silikon g'ilof", "en": "Silicone case"},
     "desc": {"ru": "Для iPhone/Samsung. Укажите модель при заказе.", "uz": "iPhone/Samsung uchun. Buyurtmada modelni ko'rsating.", "en": "For iPhone/Samsung. State your model when ordering."}},
    {"id": "c2", "cat": "case", "price": 150_000,
     "name": {"ru": "Чехол MagSafe", "uz": "MagSafe g'ilof", "en": "MagSafe case"},
     "desc": {"ru": "С магнитом для беспроводной зарядки.", "uz": "Simsiz zaryadlash uchun magnitli.", "en": "Magnetic, for wireless charging."}},
    {"id": "c3", "cat": "case", "price": 40_000,
     "name": {"ru": "Защитное стекло", "uz": "Himoya oynasi", "en": "Screen protector glass"},
     "desc": {"ru": "Закалённое, 9H. Укажите модель.", "uz": "Chiniqtirilgan, 9H. Modelni ko'rsating.", "en": "Tempered, 9H. State your model."}},
    # --- Пауэрбанки ---
    {"id": "p1", "cat": "power", "price": 180_000,
     "name": {"ru": "Пауэрбанк 10 000 мАч", "uz": "Powerbank 10 000 mAh", "en": "Power bank 10,000 mAh"},
     "desc": {"ru": "Компактный, быстрая зарядка.", "uz": "Ixcham, tez zaryadlash.", "en": "Compact, fast charging."}},
    {"id": "p2", "cat": "power", "price": 280_000,
     "name": {"ru": "Пауэрбанк 20 000 мАч", "uz": "Powerbank 20 000 mAh", "en": "Power bank 20,000 mAh"},
     "desc": {"ru": "Большая ёмкость, PD 22.5 Вт.", "uz": "Katta sig'im, PD 22.5 Vt.", "en": "High capacity, 22.5 W PD."}},
    # --- Зарядки и кабели ---
    {"id": "h1", "cat": "charge", "price": 100_000,
     "name": {"ru": "Зарядка 20 Вт", "uz": "Zaryadka 20 Vt", "en": "20 W charger"},
     "desc": {"ru": "Быстрая зарядка, USB-C.", "uz": "Tez zaryadlash, USB-C.", "en": "Fast charging, USB-C."}},
    {"id": "h2", "cat": "charge", "price": 50_000,
     "name": {"ru": "Кабель USB-C / Lightning", "uz": "USB-C / Lightning kabel", "en": "USB-C / Lightning cable"},
     "desc": {"ru": "1 метр, прочная оплётка.", "uz": "1 metr, mustahkam o'ram.", "en": "1 meter, braided."}},
    {"id": "h3", "cat": "charge", "price": 130_000,
     "name": {"ru": "Беспроводная зарядка", "uz": "Simsiz zaryadka", "en": "Wireless charger"},
     "desc": {"ru": "15 Вт, для телефона и наушников.", "uz": "15 Vt, telefon va quloqchinlar uchun.", "en": "15 W, for phone and earbuds."}},
    # --- Наушники ---
    {"id": "a1", "cat": "audio", "price": 250_000,
     "name": {"ru": "Беспроводные наушники", "uz": "Simsiz quloqchinlar", "en": "Wireless earbuds"},
     "desc": {"ru": "Bluetooth 5.3, кейс с зарядкой.", "uz": "Bluetooth 5.3, zaryadlovchi g'ilof.", "en": "Bluetooth 5.3, charging case."}},
    # --- Для блогеров ---
    {"id": "b1", "cat": "blog", "price": 120_000,
     "name": {"ru": "Петличный микрофон", "uz": "Petlichka mikrofon", "en": "Lavalier microphone"},
     "desc": {"ru": "Проводной, для телефона. Тип разъёма уточняйте.", "uz": "Simli, telefon uchun. Ulagich turini so'rang.", "en": "Wired, for phones. Ask about connector type."}},
    {"id": "b2", "cat": "blog", "price": 450_000,
     "name": {"ru": "Беспроводной микрофон (2 шт.)", "uz": "Simsiz mikrofon (2 dona)", "en": "Wireless microphone (2 pcs)"},
     "desc": {"ru": "Две петлички + приёмник, для интервью и съёмки.", "uz": "Ikki petlichka + qabul qilgich, intervyu va syomka uchun.", "en": "Two lavs + receiver, for interviews and filming."}},
    {"id": "b3", "cat": "blog", "price": 140_000,
     "name": {"ru": "Штатив с держателем", "uz": "Tutqichli shtativ", "en": "Tripod with phone holder"},
     "desc": {"ru": "Раскладной, высота до 160 см.", "uz": "Yig'iladigan, balandligi 160 sm gacha.", "en": "Foldable, up to 160 cm."}},
    {"id": "b4", "cat": "blog", "price": 160_000,
     "name": {"ru": "Кольцевая лампа", "uz": "Halqali chiroq", "en": "Ring light"},
     "desc": {"ru": "LED, 3 режима света, со штативом.", "uz": "LED, 3 ta yorug'lik rejimi, shtativ bilan.", "en": "LED, 3 light modes, with tripod."}},
]

# ---------------- ТЕКСТЫ ----------------
T = {
    "ru": {
        "choose_lang": "Выберите язык / Tilni tanlang / Choose language:",
        "welcome": "Добро пожаловать в {company}! 👋\nМы находимся в {city}. Выберите раздел:",
        "btn_catalog": "🛍 Каталог", "btn_cart": "🛒 Корзина", "btn_prices": "💰 Цены",
        "btn_delivery": "🚚 Доставка", "btn_contacts": "📞 Контакты", "btn_lang": "🌐 Язык",
        "choose_cat": "Выберите категорию:", "back": "⬅️ Назад", "add": "➕ В корзину",
        "added": "Добавлено в корзину ✅", "cart_empty": "Корзина пуста.",
        "cart_title": "🛒 Ваша корзина:", "subtotal": "Товары", "total": "Итого",
        "clear": "🗑 Очистить", "checkout": "✅ Оформить заказ", "sum": "сум",
        "prices_title": "💰 Прайс-лист:",
        "delivery_info": ("🚚 Доставка\n\n• Курьер по {city}: {fee} {cur}\n• Бесплатно от {free} {cur}\n"
                          "• Срок: {time}\n• Самовывоз — бесплатно: {address}\n• Оплата: наличными или картой при получении"),
        "contacts_info": "📞 Контакты\n\n{company}, {city}\nТел.: {phone}\nTelegram: {tg}\nАдрес: {address}\n🕒 {hours}",
        "ask_delivery": "Как получить заказ?", "courier": "🚚 Курьер", "pickup": "🏪 Самовывоз",
        "ask_name": "Как вас зовут?", "ask_phone": "Отправьте номер телефона:", "send_phone": "📱 Отправить номер",
        "ask_address": "Отправьте геолокацию кнопкой ниже 📍 или введите адрес текстом:", "send_location": "📍 Отправить геолокацию", "confirm_title": "Проверьте заказ:",
        "delivery_label": "Доставка", "phone_label": "Телефон", "address_label": "Адрес", "name_label": "Имя",
        "confirm": "✅ Подтвердить", "cancel": "❌ Отмена", "cancelled": "Заказ отменён.",
        "thanks": "Спасибо! Заказ №{id} принят. Мы скоро свяжемся с вами 🙌",
        "free": "бесплатно", "pickup_label": "Самовывоз", "courier_label": "Курьер",
    },
    "uz": {
        "choose_lang": "Выберите язык / Tilni tanlang / Choose language:",
        "welcome": "{company} ga xush kelibsiz! 👋\nBiz {city} da joylashganmiz. Bo'limni tanlang:",
        "btn_catalog": "🛍 Katalog", "btn_cart": "🛒 Savat", "btn_prices": "💰 Narxlar",
        "btn_delivery": "🚚 Yetkazib berish", "btn_contacts": "📞 Aloqa", "btn_lang": "🌐 Til",
        "choose_cat": "Kategoriyani tanlang:", "back": "⬅️ Orqaga", "add": "➕ Savatga",
        "added": "Savatga qo'shildi ✅", "cart_empty": "Savat bo'sh.",
        "cart_title": "🛒 Sizning savatingiz:", "subtotal": "Mahsulotlar", "total": "Jami",
        "clear": "🗑 Tozalash", "checkout": "✅ Buyurtma berish", "sum": "so'm",
        "prices_title": "💰 Narxlar ro'yxati:",
        "delivery_info": ("🚚 Yetkazib berish\n\n• {city} bo'ylab kuryer: {fee} {cur}\n• {free} {cur} dan boshlab bepul\n"
                          "• Muddat: {time}\n• Olib ketish — bepul: {address}\n• To'lov: qabul qilishda naqd yoki karta orqali"),
        "contacts_info": "📞 Aloqa\n\n{company}, {city}\nTel.: {phone}\nTelegram: {tg}\nManzil: {address}\n🕒 {hours}",
        "ask_delivery": "Buyurtmani qanday olasiz?", "courier": "🚚 Kuryer", "pickup": "🏪 Olib ketish",
        "ask_name": "Ismingiz nima?", "ask_phone": "Telefon raqamingizni yuboring:", "send_phone": "📱 Raqamni yuborish",
        "ask_address": "Quyidagi tugma orqali geolokatsiyani yuboring 📍 yoki manzilni matn bilan kiriting:", "send_location": "📍 Geolokatsiyani yuborish", "confirm_title": "Buyurtmani tekshiring:",
        "delivery_label": "Yetkazib berish", "phone_label": "Telefon", "address_label": "Manzil", "name_label": "Ism",
        "confirm": "✅ Tasdiqlash", "cancel": "❌ Bekor qilish", "cancelled": "Buyurtma bekor qilindi.",
        "thanks": "Rahmat! №{id} buyurtma qabul qilindi. Tez orada siz bilan bog'lanamiz 🙌",
        "free": "bepul", "pickup_label": "Olib ketish", "courier_label": "Kuryer",
    },
    "en": {
        "choose_lang": "Выберите язык / Tilni tanlang / Choose language:",
        "welcome": "Welcome to {company}! 👋\nWe are located in {city}. Choose a section:",
        "btn_catalog": "🛍 Catalog", "btn_cart": "🛒 Cart", "btn_prices": "💰 Prices",
        "btn_delivery": "🚚 Delivery", "btn_contacts": "📞 Contacts", "btn_lang": "🌐 Language",
        "choose_cat": "Choose a category:", "back": "⬅️ Back", "add": "➕ Add to cart",
        "added": "Added to cart ✅", "cart_empty": "Your cart is empty.",
        "cart_title": "🛒 Your cart:", "subtotal": "Items", "total": "Total",
        "clear": "🗑 Clear", "checkout": "✅ Checkout", "sum": "UZS",
        "prices_title": "💰 Price list:",
        "delivery_info": ("🚚 Delivery\n\n• Courier within {city}: {fee} {cur}\n• Free over {free} {cur}\n"
                          "• Time: {time}\n• Pickup is free: {address}\n• Payment: cash or card on receipt"),
        "contacts_info": "📞 Contacts\n\n{company}, {city}\nPhone: {phone}\nTelegram: {tg}\nAddress: {address}\n🕒 {hours}",
        "ask_delivery": "How would you like to receive your order?", "courier": "🚚 Courier", "pickup": "🏪 Pickup",
        "ask_name": "What is your name?", "ask_phone": "Send your phone number:", "send_phone": "📱 Share number",
        "ask_address": "Share your location with the button below 📍 or type your address:", "send_location": "📍 Share location", "confirm_title": "Check your order:",
        "delivery_label": "Delivery", "phone_label": "Phone", "address_label": "Address", "name_label": "Name",
        "confirm": "✅ Confirm", "cancel": "❌ Cancel", "cancelled": "Order cancelled.",
        "thanks": "Thank you! Order #{id} received. We will contact you soon 🙌",
        "free": "free", "pickup_label": "Pickup", "courier_label": "Courier",
    },
}
