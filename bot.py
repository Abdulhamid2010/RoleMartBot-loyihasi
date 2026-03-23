import asyncio
from loader import bot, dp, db
from handlers.start import router as start_router

async def main():
    await db.connect()
    await db.create_table()

    dp.include_router(start_router)

    print("Bot ishga tushdi kucha otib teshirur")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())