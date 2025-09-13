import asyncio
from aiogram import Bot, Router, F, Dispatcher
from aiogram.filters import Command
from bot.services.database import save, korzinka_retrieve, korzinka_btn, depts_btn, cities
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import (Message, FSInputFile, KeyboardButton,
                           ReplyKeyboardMarkup,InlineKeyboardMarkup, InlineKeyboardButton)

from bot.tg_bot.keyboards import create_keyboard, create_inline_keyboard
from config import TOKEN

bot = Bot(TOKEN)
rr = Router()
dp = Dispatcher()
dp.include_router(rr)
class Register(StatesGroup):
    main_menu = State()

@rr.message(Command('start'))
async def start(message:Message, state: FSMContext):
    await state.set_state(Register.main_menu)
    text_info = korzinka_retrieve()
    text, image_path = text_info[0][1], text_info[0][2]
    photo = FSInputFile(path="greeting.jpg")
    btn_info = korzinka_btn()
    keyboard = create_keyboard(btn_info)
    await message.answer_photo(photo=photo, caption=text, reply_markup=keyboard)

@rr.message(F.text == korzinka_btn()[0][1])
async def aboutUs(message: Message, state: FSMContext):
    info = korzinka_retrieve()
    inline_keyboard = create_inline_keyboard(info[1])
    text = info[1][1]
    await message.answer(text=text, reply_markup=inline_keyboard)


@rr.message(F.text == korzinka_btn()[2][1])
async def depts(message: Message, state: FSMContext):
    info = depts_btn()
    keyoborad = create_keyboard(info)
    await message.answer(text="Qaysi departamentda ishlamoxchisiz?", reply_markup=keyoborad)


@rr.message(lambda message: message.text in [dept[1] for dept in depts_btn()])
async def city(message: Message, state: FSMContext):
    info = cities()
    dept = message.text
    for i in info:
        if dept in i[1]:
            print(i[2])
    keyboard = create_keyboard(info)
    await message.answer(text="Qaysi departamentda ishlamoxchisiz?", reply_markup=keyboard)

async def main():
    await dp.start_polling(bot)

print('The bot is working...')
asyncio.run(main())