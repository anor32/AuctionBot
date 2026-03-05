from datetime import datetime
from typing import Optional

from aiogram.types import PhotoSize
from pydantic import BaseModel, Field, field_validator


class LotSchemaState(BaseModel):
    name: Optional[str] = Field(default=None, min_length=3, max_length=30)
    description: Optional[str] = Field(default=None, min_length=3, max_length=200)
    photo: Optional[PhotoSize] = None
    start_price: Optional[int] = Field(default=None, gt=0)
    step_bet: Optional[int] = Field(default=None, gt=0)
    end_date: Optional[str] = None

    @field_validator('photo')
    @classmethod
    def validate_photo(cls, value: PhotoSize) -> PhotoSize:
        photo = value
        if photo.file_size > 5 * 1024 * 1024:  # 5 MB
            raise ValueError(' Слишком большой размер фото (макс 5 МБ)')
        return photo

    @field_validator('end_date')
    @classmethod
    def validate_end_date(cls, date: str) -> datetime:
        date = datetime.strptime(date, "%d.%m.%Y")
        if date.date() < datetime.now().date():
            raise ValueError('PAST_DATE')
        if date.year > 2100:
            raise ValueError('YEAR_TOO_HIGH')
        return date


class DtoLotSchema(BaseModel):
    name: str = Field(default=None, min_length=3, max_length=30)
    description: str = Field(default=None, min_length=3, max_length=200)
    photo: str
    start_price: int = Field(default=None, gt=0)
    step_bet: int = Field(default=None, gt=0)
    end_date: datetime


class DtoBetSchema(BaseModel):
    amount: int
    user_id: int
    lot_id: int


class UserSchema(BaseModel):
    tg_id: int
    username: Optional[str] = None
    lot_id: int


class BetSchema(BaseModel):
    lot_id: int
    user_id: int
    amount: int
