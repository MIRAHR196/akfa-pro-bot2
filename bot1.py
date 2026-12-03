# Aiogram'ning token validatsiyasini majburiy o'chirib qo'shamiz (monkey patch)
from aiogram.utils import token

token.validate_token = lambda t: True

# Qolgan importlar va kodlar...
import asyncio
import logging
from aiogram import Bot, Dispatcher, F, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
import httpx
from aiogram.client.bot import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession

# Tokenni to'g'ridan-to'g'ri kiritamiz
TOKEN = ""

# Session orqali validatsiyani majburiy chetlab o'tamiz
bot = Bot(token=TOKEN, session=AiohttpSession())

# FastAPI serverimiz manzili
API_URL = "http://127.0.0.1:8000/calculate"

dp = Dispatcher()


# Botdagi qadamlar (States)
class OrderState(StatesGroup):
  product_type = State()
  width = State()
  height = State()
  color = State()
  mechanism = State()
  customer_name = State()
  phone = State()


# 1. Start komandasi
@dp.message(F.text == "/start")
async def cmd_start(message: types.Message, state: FSMContext):
  keyboard = ReplyKeyboardMarkup(
      keyboard=[
          [KeyboardButton(text="1: Deraza"), KeyboardButton(text="2: Eshik")],
          [KeyboardButton(text="3: Vitraj")],
      ],
      resize_keyboard=True,
  )
  await message.answer(
      "Assalomu alaykum! Akfa Pro buyurtma botiga xush kelibsiz.\nIltimos,"
      " mahsulot turini tanlang:",
      reply_markup=keyboard,
  )
  await state.set_state(OrderState.product_type)


# 2. Mahsulot turini qabul qilish
@dp.message(OrderState.product_type)
async def process_product_type(message: types.Message, state: FSMContext):
  text = message.text
  if "1" in text or "Deraza" in text:
    p_type = 1
  elif "2" in text or "Eshik" in text:
    p_type = 2
  elif "3" in text or "Vitraj" in text:
    p_type = 3
  else:
    await message.answer("Iltimos, tugmalardan birini tanlang!")
    return

  await state.update_data(product_type=p_type)
  await message.answer(
      "Ajoyib! Endi mahsulotning **eni (metrda)** ni kiriting (masalan: 1.5):",
      reply_markup=types.ReplyKeyboardRemove(),
  )
  await state.set_state(OrderState.width)


# 3. Enini (width) qabul qilish
@dp.message(OrderState.width)
async def process_width(message: types.Message, state: FSMContext):
  try:
    width = float(message.text.replace(",", "."))
    if width <= 0:
      raise ValueError
  except ValueError:
    await message.answer(
        "Iltimos, faqat musbat raqam kiriting (masalan: 1.8 yoki 2):"
    )
    return

  await state.update_data(width=width)
  await message.answer("Endi mahsulotning **bo‘yi (metrda)** ni kiriting:")
  await state.set_state(OrderState.height)


# 4. Bo‘yini (height) qabul qilish
@dp.message(OrderState.height)
async def process_height(message: types.Message, state: FSMContext):
  try:
    height = float(message.text.replace(",", "."))
    if height <= 0:
      raise ValueError
  except ValueError:
    await message.answer(
        "Iltimos, faqat musbat raqam kiriting (masalan: 2.0):"
    )
    return

  await state.update_data(height=height)

  keyboard = ReplyKeyboardMarkup(
      keyboard=[
          [KeyboardButton(text="1: Oq"), KeyboardButton(text="2: Mokriy asfalt")],
          [
              KeyboardButton(text="3: Jigarrang (Yodviy)"),
              KeyboardButton(text="4: Oltin dub"),
          ],
      ],
      resize_keyboard=True,
  )
  await message.answer("Rangni tanlang:", reply_markup=keyboard)
  await state.set_state(OrderState.color)


# 5. Rangni qabul qilish
@dp.message(OrderState.color)
async def process_color(message: types.Message, state: FSMContext):
  text = message.text
  if "1" in text or "Oq" in text:
    color = 1
  elif "2" in text or "Mokriy" in text:
    color = 2
  elif "3" in text or "Jigarrang" in text or "Yodviy" in text:
    color = 3
  elif "4" in text or "Oltin" in text:
    color = 4
  else:
    await message.answer("Iltimos, tugmalardan birini tanlang!")
    return

  await state.update_data(color=color)

  keyboard = ReplyKeyboardMarkup(
      keyboard=[
          [
              KeyboardButton(text="1: Oddiy"),
              KeyboardButton(text="2: Sifatliroq oddiy"),
          ],
          [KeyboardButton(text="5: Slojniy (Murakkab)")],
      ],
      resize_keyboard=True,
  )
  await message.answer("Mexanizm turini tanlang:", reply_markup=keyboard)
  await state.set_state(OrderState.mechanism)


# 6. Mexanizmni qabul qilish va API ga yuborish
@dp.message(OrderState.mechanism)
async def process_mechanism(message: types.Message, state: FSMContext):
  text = message.text
  if "5" in text or "Slojniy" in text:
    mech = 5
  elif "1" in text:
    mech = 1
  elif "2" in text:
    mech = 2
  else:
    mech = 1

  await state.update_data(mechanism=mech)
  await message.answer(
      "Ism va familiyangizni kiriting:",
      reply_markup=types.ReplyKeyboardRemove(),
  )
  await state.set_state(OrderState.customer_name)


# 7. Ismni qabul qilish
@dp.message(OrderState.customer_name)
async def process_name(message: types.Message, state: FSMContext):
  await state.update_data(customer_name=message.text)
  await message.answer(
      "Telefon raqamingizni kiriting (masalan: 901234567 formatida):"
  )
  await state.set_state(OrderState.phone)


# 8. Telefonni qabul qilish va FastAPI ga so'rov jo'natish
@dp.message(OrderState.phone)
async def process_phone(message: types.Message, state: FSMContext):
  phone = message.text.strip()
  await state.update_data(phone=phone)

  data = await state.get_data()

  payload = {
      "customer_name": data["customer_name"],
      "phone": data["phone"],
      "product_type": data["product_type"],
      "width": data["width"],
      "height": data["height"],
      "color": data["color"],
      "mechanism": data["mechanism"],
  }

  try:
      async with httpx.AsyncClient() as client:
        response = await client.post(API_URL, json=payload, timeout=10.0)
        if response.status_code == 200:
          res_data = response.json()
          # Server 'total_price_uzs' qaytarmoqda, shuni to'g'rilaymiz:
          price = res_data.get("total_price_uzs", 0)
          formatted_price = f"{price:,.0f}".replace(",", " ")

          await message.answer(
              f"✅ **Buyurtmangiz qabul qilindi va bazaga saqlandi!**\n\n"
              f"👤 Mijoz: {res_data.get('customer')}\n"
              f"📦 Mahsulot: {res_data.get('product')}\n"
              f"📐 O'lcham: {res_data.get('dimensions')}\n"
              f"🎨 Rang: {res_data.get('color')}\n"
              f"💰 **Hisoblangan narx: {formatted_price} so'm**\n\n"
              f"Tez orada menejerlarimiz siz bilan bog'lanishadi!"
          )
        else:
          await message.answer(
              f"❌ Xatolik! Server kodi: {response.status_code}"
          )
  except Exception as e:
      await message.answer(f"❌ Server bilan bog'lanib bo'lmadi: {e}")

  await state.clear()


async def main():
  # Tokenni to'g'ridan-to'g'ri qo'shtirnoq ichiga yozamiz
  bot = Bot(token="")
  await dp.start_polling(bot)


if __name__ == "__main__":
  logging.basicConfig(level=logging.INFO)
  asyncio.run(main())