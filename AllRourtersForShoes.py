# ShoesShopRouter.py
from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart


# Импортируем фото товаров
from ShopShoesPhotos import ShopLogo, NikeShooes, AdidasShooes, Balenciaga

# Импортируем клавиатуры для брендов и моделей (если есть)
from KeyboardForShoesShop import inline_kb, inline_kb_nike, inline_kb_adidas, inline_kb_balenciaga

from KeyboardForShoesShop import brand_shoes_nike, brand_shoes_adidas,brand_shoes_balenciaga

# Создаём роутер
user_router = Router()

# Словарь с данными брендов
# Ключ = название бренда (должно совпадать с callback_data кнопки)
# Значения = фото, подпись и клавиатура с моделями
brands_data = {
    "Nike": {
        "photo": NikeShooes,
        "keyboard": inline_kb_nike,
        "caption": "Вы выбрали бренд Nike"
    },
    "Adidas": {
        "photo": AdidasShooes,
        "keyboard": inline_kb_adidas,
        "caption": "Вы выбрали бренд Adidas"
    },
    "Balenciaga": {
        "photo": Balenciaga,
        "keyboard": inline_kb_balenciaga,
        "caption": "Вы выбрали бренд Balenciaga"
    }
}

@user_router.message(CommandStart())
async def start(message: Message, bot: Bot):
    await bot.send_photo(
        chat_id=message.chat.id,
        photo=ShopLogo,
        caption="Добро пожаловать в наш магазин SHOE HUB, выберите бренд обуви",
        reply_markup=inline_kb  # кнопки с брендами
    )


@user_router.callback_query(F.data.in_(brands_data.keys()))
async def brand_callback(query: CallbackQuery, bot: Bot):
    """
    Обрабатывает нажатие любой кнопки бренда.
    Берёт данные из словаря brands_data.
    """
    brand = query.data          # получаем, какой бренд нажал пользователь
    data = brands_data[brand]   # достаём фото, подпись и клавиатуру
    
    await query.message.answer_photo(
        photo=data["photo"],    # фото выбранного бренда
        caption=data["caption"],# подпись
        reply_markup=data["keyboard"]  # кнопки с моделями
    )
    await query.answer()        # закрываем "часики" на кнопке
    
# На нажатие конкретной модели Nike
@user_router.callback_query(lambda c: c.data in brand_shoes_nike)
async def nike_model_callback(query: CallbackQuery, bot: Bot):
    # Удаляем сообщение с кнопкой модели
    await bot.delete_message(chat_id=query.message.chat.id, message_id=query.message.message_id)

    # Берём данные модели
    model = query.data
    data = brand_shoes_nike[model]

    # Отправляем фото модели с описанием
    await bot.send_photo(
        chat_id=query.message.chat.id,
        photo=data["photo"],
        caption=f"{data['Brand']} {model}\nЦена: {data['Price']}\n{data['Description']}"
    )
    await query.answer()

    # На нажатие конкретной модели Nike
@user_router.callback_query(lambda c: c.data in brand_shoes_adidas)
async def adidas_model_callback(query: CallbackQuery, bot: Bot):
    # Удаляем сообщение с кнопкой модели
    await bot.delete_message(chat_id=query.message.chat.id, message_id=query.message.message_id)

    # Берём данные модели
    model = query.data
    data = brand_shoes_adidas[model]

    # Отправляем фото модели с описанием
    await bot.send_photo(
        chat_id=query.message.chat.id,
        photo=data["photo"],
        caption=f"{data['Brand']} {model}\nЦена: {data['Price']}\n{data['Description']}"
    )
    await query.answer()

@user_router.callback_query(lambda c: c.data in brand_shoes_balenciaga)
async def balenciaga_model_callback(query: CallbackQuery, bot: Bot):
    # Удаляем сообщение с кнопкой модели
    await bot.delete_message(chat_id=query.message.chat.id, message_id=query.message.message_id)

    # Берём данные модели
    model = query.data
    data = brand_shoes_balenciaga[model]

    # Отправляем фото модели с описанием
    await bot.send_photo(
        chat_id=query.message.chat.id,
        photo=data["photo"],
        caption=f"{data['Brand']} {model}\nЦена: {data['Price']}\n{data['Description']}"
    )
    await query.answer()



