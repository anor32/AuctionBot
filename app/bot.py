import asyncio
import logging
from loader import dp, bot
from handlers.user import commands
async def main():
    try:
        dp.include_router(commands.router)
        await dp.start_polling(bot)

        await bot.session.close()
    except Exception as ex:
        print(ex)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    logging.info('Запуск бота')
    asyncio.run(main())
