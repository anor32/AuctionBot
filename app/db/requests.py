from datetime import datetime

from certifi import where
from sqlalchemy import select
from sqlalchemy.orm import joinedload

from app.db.models import Lot, LotStatus, User, Bet
from app.settings.db_conn import async_session
from app.schemes import DtoLotSchema, BetSchema


class DBQueries:
    @staticmethod
    async def create_lot( data: DtoLotSchema) -> int:
        async with async_session() as session:
            lot_data = data.model_dump()
            lot_data['status'] = LotStatus.ACTIVE
            lot = Lot(**lot_data)
            session.add(lot)
            await session.flush()
            lot_id = lot.id
            await session.commit()

            return lot_id

    @staticmethod
    async def  get_lot(id:int)-> Lot:
        async with async_session() as session:
            lot = await session.scalar(select(Lot).where(Lot.id == id))
        return lot

    @staticmethod
    async def get_user_or_create( user_data: dict) -> None | User:
        tg_id = user_data['tg_id']
        async with async_session() as session:
            user = await  session.scalar(select(User).where(User.tg_id == tg_id))

            if not user:
                session.add(User(**user_data))
                await session.commit()
                return

            if 'lot_id' in user_data:
                user.lot_id = user_data['lot_id']
                await session.commit()
            return user
           
    @staticmethod
    async def get_last_bet(lot_id:int)-> tuple[Bet | None, Bet | None]:
        async with async_session() as session:
            result  = await session.scalars(
                select(Bet)
                .where(Bet.lot_id == lot_id)
                .order_by(Bet.created_at.desc())
                .options(
                    joinedload(Bet.user),
                    joinedload(Bet.lot)
                )
                .limit(2))
            bets = result.all()
            last_bet = bets[0] if bets else None
            prev_bet= bets[-1] if len(bets)>1 else None
        return last_bet, prev_bet

    @staticmethod
    async def update_lot(lot_id:int , **kwargs) -> int | None:
        print(kwargs)
        async with async_session() as session:
            lot = await session.get(Lot, lot_id)
            if not lot:
                return None
            lot_id = lot.id
            for key, value in kwargs.items():
                if hasattr(lot, key):
                    setattr(lot, key, value)
            await session.commit()

            return lot_id

    @staticmethod
    async def create_bet( bet_data: BetSchema) -> None:
        async with async_session() as session:
            session.add(Bet(**bet_data.model_dump()))
            await session.commit()

    @staticmethod
    async def show_all_lots():
        async with async_session() as session:
            result = await session.execute(select(Lot.id, Lot.name))
            lots = result.all()
            print("Лоты в БД:", [(lot.id, lot.name) for lot in lots])

    @staticmethod
    async def check_lots()-> list[Lot]:
        async with async_session() as session:
            results = session.scalars(select(Lot).where(Lot.end_date == datetime.now()).where(Lot.status == 'active'))
            lots = results.all()
            return lots

    @staticmethod
    async def close_lot(lot:Lot)->None:
        async with async_session() as session:
            at_lot= session.merge(lot)
            at_lot.status = 'closed'
            await session.commit()
            return

    @staticmethod
    async def get_winner(lot):
        async with async_session() as session:
            winner = session.scalar(User).where(User.lot_id == lot.id)
        return winner