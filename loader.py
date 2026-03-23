from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from database.db import Database

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

db = Database()