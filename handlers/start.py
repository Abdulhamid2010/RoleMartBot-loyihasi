from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message()
async def start(msg: Message):
    if msg.text == "/start":
        await msg.answer("Assalomu alaykum kuchani RoleMartBoti ga xush kelibsiz")