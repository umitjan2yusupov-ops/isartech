# -*- coding: utf-8 -*-
"""Telegram-бот Isartech (aiogram 3). Запуск: python bot.py"""
import asyncio
import logging
import os
import sqlite3
import time

from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import (CallbackQuery, KeyboardButton, Message,
                           ReplyKeyboardMarkup, ReplyKeyboardRemove)
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder

import data
from data import T


# ---------- настройки из .env ----------
def load_env(path=".env"):
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


load_env()
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()]

# ---------- база ----------
db = sqlite3.connect("isartech.db")
db.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, lang TEXT)")
db.execute("""CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, name TEXT, phone TEXT,
    delivery TEXT, address TEXT, items TEXT, total TEXT, created INTEGER)""")
db.commit()

langs_cache = {r[0]: r[1] for r in db.execute("SELECT user_id, lang FROM users")}
carts = {}  # user_id -> {product_id: qty}
PRODUCTS = {p["id"]: p for p in data.PRODUCTS}


def lang_of(uid):
    return langs_cache.get(uid, "ru")


def tr(uid, key, **kw):
    text = T[lang_of(uid)][key]
    return text.format(**kw) if kw else text


def money(n):
    return f"{n:,}".replace(",", " ")


def pname(p, uid):
    return p["name"][lang_of(uid)]


def btn_filter(key):
    return F.text.in_({T[l][key] for l in T})


def menu_kb(uid):
    b = ReplyKeyboardBuilder()
    for k in ("btn_catalog", "btn_cart", "btn_prices", "btn_delivery", "btn_contacts", "btn_lang"):
        b.button(text=tr(uid, k))
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def lang_kb():
    b = InlineKeyboardBuilder()
    for code, title in data.LANGS.items():
        b.button(text=title, callback_data=f"lang:{code}")
    b.adjust(1)
    return b.as_markup()


def price_txt(uid, p, qty=1):
    v = p["price"] * qty
    return f"{money(v)} $" if p.get("cur", "UZS") == "USD" else f"{money(v)} {tr(uid, 'sum')}"


def sums_txt(uid, sums):
    return " + ".join(f"{money(v)} $" if c == "USD" else f"{money(v)} {tr(uid, 'sum')}"
                      for c, v in sorted(sums.items()))


def calc(uid, delivery):
    """Суммы по валютам {'USD': .., 'UZS': ..} и плата за доставку (сум)."""
    sums = {}
    for pid, q in carts.get(uid, {}).items():
        p = PRODUCTS[pid]
        cur = p.get("cur", "UZS")
        sums[cur] = sums.get(cur, 0) + p["price"] * q
    fee = 0
    # Доставка платная только для заказов целиком в сумах ниже порога.
    # Заказы с iPhone (USD) доставляются бесплатно.
    if delivery == "courier" and set(sums) == {"UZS"} and sums["UZS"] < data.FREE_DELIVERY_FROM:
        fee = data.DELIVERY_FEE
        sums["UZS"] += fee
    return sums, fee


def location_kb(uid):
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=tr(uid, "send_location"), request_location=True)]],
        resize_keyboard=True)


class Order(StatesGroup):
    delivery = State()
    name = State()
    phone = State()
    address = State()
    confirm = State()


router = Router()


# ---------- старт и язык ----------
@router.message(CommandStart())
async def start(m: Message, state: FSMContext):
    await state.clear()
    if m.from_user.id not in langs_cache:
        await m.answer(T["ru"]["choose_lang"], reply_markup=lang_kb())
    else:
        await show_menu(m)


async def show_menu(m: Message):
    uid = m.chat.id
    await m.answer(tr(uid, "welcome", company=data.COMPANY, city=data.CITY[lang_of(uid)]),
                   reply_markup=menu_kb(uid))


@router.message(btn_filter("btn_lang"))
async def change_lang(m: Message, state: FSMContext):
    await state.clear()
    await m.answer(T["ru"]["choose_lang"], reply_markup=lang_kb())


@router.callback_query(F.data.startswith("lang:"))
async def set_lang(c: CallbackQuery):
    code = c.data.split(":")[1]
    langs_cache[c.from_user.id] = code
    db.execute("INSERT OR REPLACE INTO users VALUES (?, ?)", (c.from_user.id, code))
    db.commit()
    await c.message.delete()
    await show_menu(c.message)
    await c.answer()


# ---------- каталог ----------
@router.message(btn_filter("btn_catalog"))
async def catalog(m: Message, state: FSMContext):
    await state.clear()
    await m.answer(tr(m.from_user.id, "choose_cat"), reply_markup=cats_kb(m.from_user.id))


def cats_kb(uid):
    b = InlineKeyboardBuilder()
    for cid, names in data.CATEGORIES.items():
        b.button(text=names[lang_of(uid)], callback_data=f"cat:{cid}")
    b.adjust(1)
    return b.as_markup()


@router.callback_query(F.data == "cats")
async def back_cats(c: CallbackQuery):
    await c.message.edit_text(tr(c.from_user.id, "choose_cat"), reply_markup=cats_kb(c.from_user.id))
    await c.answer()


@router.callback_query(F.data.startswith("cat:"))
async def show_cat(c: CallbackQuery):
    uid = c.from_user.id
    cid = c.data.split(":")[1]
    b = InlineKeyboardBuilder()
    for p in data.PRODUCTS:
        if p["cat"] == cid:
            b.button(text=f"{pname(p, uid)} — {price_txt(uid, p)}", callback_data=f"prod:{p['id']}")
    b.button(text=tr(uid, "back"), callback_data="cats")
    b.adjust(1)
    await c.message.edit_text(data.CATEGORIES[cid][lang_of(uid)], reply_markup=b.as_markup())
    await c.answer()


@router.callback_query(F.data.startswith("prod:"))
async def show_prod(c: CallbackQuery):
    uid = c.from_user.id
    p = PRODUCTS[c.data.split(":")[1]]
    text = f"<b>{pname(p, uid)}</b>\n\n{p['desc'][lang_of(uid)]}\n\n💵 {price_txt(uid, p)}"
    b = InlineKeyboardBuilder()
    b.button(text=tr(uid, "add"), callback_data=f"add:{p['id']}")
    b.button(text=tr(uid, "back"), callback_data=f"cat:{p['cat']}")
    b.adjust(1)
    await c.message.edit_text(text, reply_markup=b.as_markup(), parse_mode="HTML")
    await c.answer()


@router.callback_query(F.data.startswith("add:"))
async def add_cart(c: CallbackQuery):
    cart = carts.setdefault(c.from_user.id, {})
    pid = c.data.split(":")[1]
    cart[pid] = cart.get(pid, 0) + 1
    await c.answer(tr(c.from_user.id, "added"))


# ---------- цены ----------
@router.message(btn_filter("btn_prices"))
async def prices(m: Message, state: FSMContext):
    await state.clear()
    uid = m.from_user.id
    lines = [tr(uid, "prices_title")]
    for cid, names in data.CATEGORIES.items():
        lines.append(f"\n<b>{names[lang_of(uid)]}</b>")
        for p in data.PRODUCTS:
            if p["cat"] == cid:
                lines.append(f"• {pname(p, uid)} — {price_txt(uid, p)}")
    await m.answer("\n".join(lines), parse_mode="HTML")


# ---------- доставка и контакты ----------
@router.message(btn_filter("btn_delivery"))
async def delivery_info(m: Message, state: FSMContext):
    await state.clear()
    uid, l = m.from_user.id, lang_of(m.from_user.id)
    await m.answer(tr(uid, "delivery_info", city=data.CITY[l], fee=money(data.DELIVERY_FEE),
                      free=money(data.FREE_DELIVERY_FROM), cur=tr(uid, "sum"),
                      time=data.DELIVERY_TIME[l], address=data.ADDRESS[l]))


@router.message(btn_filter("btn_contacts"))
async def contacts(m: Message, state: FSMContext):
    await state.clear()
    uid, l = m.from_user.id, lang_of(m.from_user.id)
    await m.answer(tr(uid, "contacts_info", company=data.COMPANY, city=data.CITY[l], phone=data.PHONE,
                      tg=data.TELEGRAM_CONTACT, address=data.ADDRESS[l], hours=data.WORK_HOURS[l]))
    if data.LOCATION:
        await m.answer_location(*data.LOCATION)


# ---------- корзина ----------
def cart_view(uid):
    cart = carts.get(uid, {})
    if not cart:
        return tr(uid, "cart_empty"), None
    lines = [tr(uid, "cart_title"), ""]
    b = InlineKeyboardBuilder()
    for pid, q in cart.items():
        p = PRODUCTS[pid]
        lines.append(f"• {pname(p, uid)} × {q} = {price_txt(uid, p, q)}")
        b.button(text="➖", callback_data=f"dec:{pid}")
        b.button(text=f"{pname(p, uid)[:18]} ({q})", callback_data="noop")
        b.button(text="➕", callback_data=f"inc:{pid}")
    sums, _ = calc(uid, "pickup")
    lines += ["", f"{tr(uid, 'subtotal')}: {sums_txt(uid, sums)}"]
    b.button(text=tr(uid, "checkout"), callback_data="checkout")
    b.button(text=tr(uid, "clear"), callback_data="clear")
    b.adjust(*([3] * len(cart)), 1, 1)
    return "\n".join(lines), b.as_markup()


@router.message(btn_filter("btn_cart"))
async def cart(m: Message, state: FSMContext):
    await state.clear()
    text, kb = cart_view(m.from_user.id)
    await m.answer(text, reply_markup=kb)


@router.callback_query(F.data == "noop")
async def noop(c: CallbackQuery):
    await c.answer()


@router.callback_query(F.data.regexp(r"^(inc|dec):"))
async def change_qty(c: CallbackQuery):
    uid = c.from_user.id
    act, pid = c.data.split(":")
    cart_ = carts.setdefault(uid, {})
    if act == "inc":
        cart_[pid] = cart_.get(pid, 0) + 1
    else:
        cart_[pid] = cart_.get(pid, 0) - 1
        if cart_[pid] <= 0:
            cart_.pop(pid, None)
    text, kb = cart_view(uid)
    await c.message.edit_text(text, reply_markup=kb)
    await c.answer()


@router.callback_query(F.data == "clear")
async def clear_cart(c: CallbackQuery):
    carts[c.from_user.id] = {}
    await c.message.edit_text(tr(c.from_user.id, "cart_empty"))
    await c.answer()


# ---------- оформление ----------
@router.callback_query(F.data == "checkout")
async def checkout(c: CallbackQuery, state: FSMContext):
    uid = c.from_user.id
    if not carts.get(uid):
        return await c.answer(tr(uid, "cart_empty"), show_alert=True)
    b = InlineKeyboardBuilder()
    b.button(text=tr(uid, "courier"), callback_data="dl:courier")
    b.button(text=tr(uid, "pickup"), callback_data="dl:pickup")
    b.adjust(2)
    await state.set_state(Order.delivery)
    await c.message.answer(tr(uid, "ask_delivery"), reply_markup=b.as_markup())
    await c.answer()


@router.callback_query(Order.delivery, F.data.startswith("dl:"))
async def pick_delivery(c: CallbackQuery, state: FSMContext):
    await state.update_data(delivery=c.data.split(":")[1])
    await state.set_state(Order.name)
    await c.message.answer(tr(c.from_user.id, "ask_name"), reply_markup=ReplyKeyboardRemove())
    await c.answer()


@router.message(Order.name)
async def get_name(m: Message, state: FSMContext):
    await state.update_data(name=m.text)
    await state.set_state(Order.phone)
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=tr(m.from_user.id, "send_phone"), request_contact=True)]],
        resize_keyboard=True)
    await m.answer(tr(m.from_user.id, "ask_phone"), reply_markup=kb)


@router.message(Order.phone)
async def get_phone(m: Message, state: FSMContext):
    phone = m.contact.phone_number if m.contact else (m.text or "")
    await state.update_data(phone=phone)
    d = await state.get_data()
    if d["delivery"] == "courier":
        await state.set_state(Order.address)
        await m.answer(tr(m.from_user.id, "ask_address"), reply_markup=location_kb(m.from_user.id))
    else:
        await state.update_data(address="—")
        await ask_confirm(m, state)


@router.message(Order.address)
async def get_address(m: Message, state: FSMContext):
    if m.location:
        lat, lon = m.location.latitude, m.location.longitude
        await state.update_data(address=f"📍 {lat:.5f}, {lon:.5f}", lat=lat, lon=lon)
    elif m.text:
        await state.update_data(address=m.text, lat=None, lon=None)
    else:
        return await m.answer(tr(m.from_user.id, "ask_address"), reply_markup=location_kb(m.from_user.id))
    await ask_confirm(m, state)


def order_summary(uid, d):
    sums, fee = calc(uid, d["delivery"])
    lines = [tr(uid, "confirm_title"), ""]
    for pid, q in carts[uid].items():
        p = PRODUCTS[pid]
        lines.append(f"• {pname(p, uid)} × {q} = {price_txt(uid, p, q)}")
    dl = tr(uid, "courier_label" if d["delivery"] == "courier" else "pickup_label")
    fee_txt = tr(uid, "free") if fee == 0 else f"{money(fee)} {tr(uid, 'sum')}"
    lines += ["", f"{tr(uid, 'delivery_label')}: {dl} ({fee_txt})",
              f"{tr(uid, 'name_label')}: {d['name']}", f"{tr(uid, 'phone_label')}: {d['phone']}",
              f"{tr(uid, 'address_label')}: {d['address']}", "",
              f"<b>{tr(uid, 'total')}: {sums_txt(uid, sums)}</b>"]
    return "\n".join(lines), sums_txt(uid, sums)


async def ask_confirm(m: Message, state: FSMContext):
    uid = m.from_user.id
    d = await state.get_data()
    text, _ = order_summary(uid, d)
    b = InlineKeyboardBuilder()
    b.button(text=tr(uid, "confirm"), callback_data="ok")
    b.button(text=tr(uid, "cancel"), callback_data="no")
    b.adjust(2)
    await state.set_state(Order.confirm)
    await m.answer(text, reply_markup=b.as_markup(), parse_mode="HTML")


@router.callback_query(Order.confirm, F.data == "no")
async def order_no(c: CallbackQuery, state: FSMContext):
    await state.clear()
    await c.message.answer(tr(c.from_user.id, "cancelled"), reply_markup=menu_kb(c.from_user.id))
    await c.answer()


@router.callback_query(Order.confirm, F.data == "ok")
async def order_ok(c: CallbackQuery, state: FSMContext, bot: Bot):
    uid = c.from_user.id
    d = await state.get_data()
    _, total = order_summary(uid, d)
    items = "; ".join(f"{PRODUCTS[p]['name']['ru']} x{q}" for p, q in carts[uid].items())
    cur = db.execute("INSERT INTO orders (user_id,name,phone,delivery,address,items,total,created) "
                     "VALUES (?,?,?,?,?,?,?,?)",
                     (uid, d["name"], d["phone"], d["delivery"], d["address"], items, total, int(time.time())))
    db.commit()
    oid = cur.lastrowid
    note = (f"🆕 Заказ №{oid}\n{items}\n\nИмя: {d['name']}\nТел.: {d['phone']}\n"
            f"Доставка: {d['delivery']}\nАдрес: {d['address']}\nИтого: {total}\n"
            f"Клиент: @{c.from_user.username or c.from_user.id}")
    lat, lon = d.get("lat"), d.get("lon")
    if lat is not None:
        note += f"\n📍 https://maps.google.com/?q={lat},{lon}"
    for admin in ADMIN_IDS:
        try:
            await bot.send_message(admin, note)
            if lat is not None:
                await bot.send_location(admin, lat, lon)
        except Exception as e:
            logging.warning("Не удалось уведомить админа %s: %s", admin, e)
    carts[uid] = {}
    await state.clear()
    await c.message.answer(tr(uid, "thanks", id=oid), reply_markup=menu_kb(uid))
    await c.answer()


@router.message(Command("orders"))
async def admin_orders(m: Message):
    if m.from_user.id not in ADMIN_IDS:
        return
    rows = db.execute("SELECT id,name,phone,total FROM orders ORDER BY id DESC LIMIT 10").fetchall()
    await m.answer("\n".join(f"№{r[0]} {r[1]} {r[2]} — {r[3]}" for r in rows) or "Заказов пока нет")


async def main():
    if not BOT_TOKEN:
        raise SystemExit("Укажите BOT_TOKEN в файле .env")
    logging.basicConfig(level=logging.INFO)
    bot = Bot(BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
