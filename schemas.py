from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ColorFilterPresets(BaseModel):
    label: str
    hue_min: float
    hue_max: float
    display_hex: str
    sort_order: int
    created_at_dt: Optional[Any]=None


class ReadColorFilterPresets(BaseModel):
    label: str
    hue_min: float
    hue_max: float
    display_hex: str
    sort_order: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Hearts(BaseModel):
    user_id: int
    post_id: int
    created_at_dt: Optional[Any]=None


class ReadHearts(BaseModel):
    user_id: int
    post_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PostHexColors(BaseModel):
    post_id: int
    hex_code: str
    sort_order: int
    hue: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadPostHexColors(BaseModel):
    post_id: int
    hex_code: str
    sort_order: int
    hue: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Posts(BaseModel):
    user_id: int
    post_type: str
    image_url: Optional[str]=None
    hex_codes: Optional[str]=None
    dominant_hue: Optional[float]=None
    mood_label: Optional[str]=None
    heart_count: int
    created_at_dt: Optional[Any]=None


class ReadPosts(BaseModel):
    user_id: int
    post_type: str
    image_url: Optional[str]=None
    hex_codes: Optional[str]=None
    dominant_hue: Optional[float]=None
    mood_label: Optional[str]=None
    heart_count: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PresenceSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_token: str
    last_seen_dt: Any
    created_at_dt: Optional[Any]=None


class ReadPresenceSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_token: str
    last_seen_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    username: str
    avatar_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    username: str
    avatar_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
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




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPosts(BaseModel):
    user_id: int = Field(...)
    post_type: str = Field(..., max_length=20)
    image_url: Optional[str]=None
    hex_codes: Optional[str]=None
    dominant_hue: Optional[Any]=None
    mood_label: Optional[str]=None
    heart_count: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    post_type: str = Field(..., max_length=20)
    image_url: Optional[str]=None
    hex_codes: Optional[str]=None
    dominant_hue: Optional[Any]=None
    mood_label: Optional[str]=None
    heart_count: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPresenceSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_token: str = Field(..., max_length=255)
    last_seen_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPresenceSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    session_token: str = Field(..., max_length=255)
    last_seen_dt: str = Field(..., max_length=100)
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



class PostPostHexColors(BaseModel):
    post_id: Union[int, float] = Field(...)
    hex_code: str = Field(..., max_length=7)
    sort_order: Union[int, float] = Field(...)
    hue: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostHexColorsId(BaseModel):
    id: str = Field(..., max_length=100)
    post_id: Union[int, float] = Field(...)
    hex_code: str = Field(..., max_length=7)
    sort_order: Union[int, float] = Field(...)
    hue: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostHearts(BaseModel):
    user_id: Union[int, float] = Field(...)
    post_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHeartsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    post_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    username: str = Field(..., max_length=50)
    avatar_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    username: str = Field(..., max_length=50)
    avatar_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostColorFilterPresets(BaseModel):
    label: str = Field(..., max_length=50)
    hue_min: Any = Field(...)
    hue_max: Any = Field(...)
    display_hex: str = Field(..., max_length=7)
    sort_order: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutColorFilterPresetsId(BaseModel):
    id: str = Field(..., max_length=100)
    label: str = Field(..., max_length=50)
    hue_min: Any = Field(...)
    hue_max: Any = Field(...)
    display_hex: str = Field(..., max_length=7)
    sort_order: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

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


class GetPostsIdQueryParams(BaseModel):
    """Query parameter validation for get_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPresenceSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_presence_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePresenceSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_presence_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPostHexColorsIdQueryParams(BaseModel):
    """Query parameter validation for get_post_hex_colors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePostHexColorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_post_hex_colors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHeartsIdQueryParams(BaseModel):
    """Query parameter validation for get_hearts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHeartsIdQueryParams(BaseModel):
    """Query parameter validation for delete_hearts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetColorFilterPresetsIdQueryParams(BaseModel):
    """Query parameter validation for get_color_filter_presets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteColorFilterPresetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_color_filter_presets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
