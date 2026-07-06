from pathlib import Path

from aiogram import F, Router, types
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from loader import router
from loader import dp, bot
from detect import defect


import app.keyboards.commandkb.keyboards as kb
import app.keyboards.admin_panel_kb.adminkb as keyboard
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
import app.db.requests as rq

router = Router()
BOT_ROOT = Path(__file__).resolve().parents[3]
TMP_DIR = BOT_ROOT / "tmp"


class Form(StatesGroup):
    photo = State()



@router.message(CommandStart())
async def cmd_start(message: Message):
    await rq.set_user(message.from_user.id)
    if await rq.get_user_status(message.from_user.id) == True:
        await message.answer('Привет! Я телеграм-бот "Птичка"🐦, помощник в мире разумного потребления!', reply_markup=kb.main_admin)
    else: await message.answer('Привет! Я телеграм-бот "Птичка"🐦, помощник в мире разумного потребления!', reply_markup=kb.main)
    await message.answer_sticker('CAACAgIAAxkBAAEEpw5mF95a18_KKLecDsJP8WKI0w2jtgACQkIAAkW6iUhj3hKdzjuC5jQE')

@router.message(F.text == '📝Админ-панель')
async def admin_panel(message: Message):
    if await rq.get_user_status(message.from_user.id) == True:
        await message.answer(f'Добро пожаловать в админ-панель, {message.from_user.first_name}', reply_markup=keyboard.admin)



@router.message(F.text == '🔍Определить тип вторсырья')
async def photo_detect(message: Message, state: FSMContext):
    await message.answer(f'🔍Жду фото...',)
    # await state.set_state(Form.photo)

@router.message(F.photo)
async def photo_detect(message: Message):
    TMP_DIR.mkdir(exist_ok=True)
    photo_path = TMP_DIR / f"{message.from_user.id}_last_photo.jpg"
    await message.bot.download(file=message.photo[-1].file_id, destination=photo_path)
    await message.answer(defect(photo_path))
