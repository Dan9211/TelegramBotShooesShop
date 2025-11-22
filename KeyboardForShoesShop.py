from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from ShopShoesPhotos import NIkeForce1,AirJordan1,dunk,StanSmith,Superstar,Ultraboost,TrackSneakers,TripleS,SpeedTrainer


# Словарь с брендами и моделями
brands = {
    "Nike": ["Air Force 1", "Air Jordan 1", "Dunk"],
    "Adidas": ["Stan Smith", "Superstar", "Ultraboost"],
    "Balenciaga": ["Triple S", "Speed Trainer", "Track Sneakers"]
}

# 1️⃣ Основное меню брендов
inline_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text=f"обувь {brand}", callback_data=brand)]
        for brand in brands.keys()
    ]
)

# 2️⃣ Клавиатуры с моделями для каждого бренда
brand_keyboards = {}
for brand, models in brands.items():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"обувь {model}", callback_data=model)]
            for model in models
        ]
    )
    brand_keyboards[brand] = keyboard

# Пример использования:
inline_kb_nike = brand_keyboards["Nike"]
inline_kb_adidas = brand_keyboards["Adidas"]
inline_kb_balenciaga = brand_keyboards["Balenciaga"]

brand_shoes_nike = {
    "Air Force 1":{
        "Brand": "Nike",
        "Price": "150$",
        "Description":"classic pair",
        "photo": NIkeForce1
    },
        "Air Jordan 1":{
        "Brand": "Nike",
        "Price": "250$",
        "Description":"legendary Jordan shooes",
        "photo": AirJordan1
    },
        "Dunk":{
        "Brand": "Nike",
        "Price": "90$",
        "Description":"shooes for everyday",
        "photo": dunk
    },
}
brand_shoes_adidas = {
    "Stan Smith":{
        "Brand": "Adidas",
        "Price": "170$",
        "Description":"classic pair",
        "photo": StanSmith
    },
        "Superstar":{
        "Brand": "Adidas",
        "Price": "150$",
        "Description":"legendary shooes",
        "photo": Superstar
    },
        "Ultraboost":{
        "Brand": "Adidas",
        "Price": "130$",
        "Description":"shooes for everyday",
        "photo": Ultraboost
    },
}
brand_shoes_balenciaga = {
    "Triple S":{
        "Brand": "Balenciaga",
        "Price": "320$",
        "Description":"classic pair",
        "photo": TripleS
    },
        "Speed Trainer":{
        "Brand": "Balenciaga",
        "Price": "220$",
        "Description":"legendary shooes",
        "photo": SpeedTrainer
    },
        "Track Sneakers":{
        "Brand": "Balenciaga",
        "Price": "480$",
        "Description":"shooes for everyday",
        "photo": TrackSneakers
    },
}