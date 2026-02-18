import asyncio
import logging

from app.handlers.admin.commands import admin_router
from app.handlers.user import callbacks  as user_callbacks
from app.handlers.admin import callbacks  as admin_callbacks
from loader import dp, bot
from handlers.user import commands as user_router

async def main():
    try:
        dp.include_router(admin_router)
        dp.include_router(user_router.router)
        dp.include_router(user_callbacks.callback_router)
        dp.include_router(admin_callbacks.callback_router)
        await dp.start_polling(bot)

        await bot.session.close()
    except Exception as ex:
        print(ex)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    logging.info('Запуск бота')
    asyncio.run(main())

