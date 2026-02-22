import logging

from aiogram import BaseMiddleware

from app.settings.config import admins_id


class PermissionMiddleware(BaseMiddleware):

   async def __call__(self, handler, event , data):

        user_id = event.from_user.id
        if user_id not in admins_id:
            return event.answer('Только админы')

        return await handler(event,data)