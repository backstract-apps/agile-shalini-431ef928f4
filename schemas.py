from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskCategories(BaseModel):
    task_id: int
    category_id: int


class ReadTaskCategories(BaseModel):
    task_id: int
    category_id: int
    class Config:
        from_attributes = True




class PostCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskCategories(BaseModel):
    task_id: Union[int, float] = Field(...)
    category_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskCategoriesTaskId(BaseModel):
    task_id: Union[int, float] = Field(...)
    category_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskCategoriesTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_categories_task_id"""
    task_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTaskCategoriesTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_categories_task_id"""
    task_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
