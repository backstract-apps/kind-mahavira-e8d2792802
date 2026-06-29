from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DailyWords(BaseModel):
    word: str
    game_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadDailyWords(BaseModel):
    word: str
    game_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GameGuesses(BaseModel):
    game_id: Optional[Union[int, float]]=None
    guess_word: str
    attempt_order: int
    created_at_dt: Optional[Any]=None


class ReadGameGuesses(BaseModel):
    game_id: Optional[Union[int, float]]=None
    guess_word: str
    attempt_order: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Games(BaseModel):
    user_id: Optional[Union[int, float]]=None
    daily_word_id: Optional[Union[int, float]]=None
    is_won: Optional[Union[int, float]]=None
    attempts_count: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGames(BaseModel):
    user_id: Optional[Union[int, float]]=None
    daily_word_id: Optional[Union[int, float]]=None
    is_won: Optional[Union[int, float]]=None
    attempts_count: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserStats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    current_streak: Optional[Union[int, float]]=None
    max_streak: Optional[Union[int, float]]=None
    updated_at_dt: Optional[Any]=None


class ReadUserStats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    current_streak: Optional[Union[int, float]]=None
    max_streak: Optional[Union[int, float]]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGameGuesses(BaseModel):
    game_id: Optional[int]=None
    guess_word: str = Field(..., max_length=5)
    attempt_order: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGameGuessesId(BaseModel):
    id: str = Field(..., max_length=100)
    game_id: Optional[Union[int, float]]=None
    guess_word: str = Field(..., max_length=5)
    attempt_order: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyWords(BaseModel):
    word: str = Field(..., max_length=5)
    game_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyWordsId(BaseModel):
    id: str = Field(..., max_length=100)
    word: str = Field(..., max_length=5)
    game_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserStats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    current_streak: Optional[Union[int, float]]=None
    max_streak: Optional[Union[int, float]]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserStatsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    current_streak: Optional[Union[int, float]]=None
    max_streak: Optional[Union[int, float]]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGames(BaseModel):
    user_id: Optional[Union[int, float]]=None
    daily_word_id: Optional[Union[int, float]]=None
    is_won: Optional[Union[int, float]]=None
    attempts_count: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGamesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    daily_word_id: Optional[Union[int, float]]=None
    is_won: Optional[Union[int, float]]=None
    attempts_count: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyWordsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGameGuessesIdQueryParams(BaseModel):
    """Query parameter validation for get_game_guesses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyWordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGameGuessesIdQueryParams(BaseModel):
    """Query parameter validation for delete_game_guesses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserStatsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserStatsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGamesIdQueryParams(BaseModel):
    """Query parameter validation for get_games_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGamesIdQueryParams(BaseModel):
    """Query parameter validation for delete_games_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
