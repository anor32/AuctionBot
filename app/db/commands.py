import asyncio
import logging

import typer
from app.db.models import Base
from app.settings.db_conn import engine as async_engine

app = typer.Typer()

logging.basicConfig(level=logging.INFO)


async def create_db():

    logging.info(" Асинхронное создание базы данных...")

    async with async_engine.begin() as conn:

        await conn.run_sync(Base.metadata.create_all)
    logging.info(" База данных успешно создана (асинхронно)!")

async def drop_db():
    logging.info('дроп бд')
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await async_engine.dispose()



@app.command()
def create():

    asyncio.run(create_db())


@app.command()
def drop():
    asyncio.run(drop_db())


if __name__ == "__main__":
    app()