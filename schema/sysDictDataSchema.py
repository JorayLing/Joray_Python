from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class BaseSchema(BaseModel):
    class Config:
        allow_population_by_field_name = True
        alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))


class SysDictDataBase(BaseSchema):

    dict_sort: Optional[int] = Field(None, alias="dictSort")

    dict_label: Optional[str] = Field(None, alias="dictLabel")

    dict_value: Optional[str] = Field(None, alias="dictValue")

    dict_type: Optional[str] = Field(None, alias="dictType")

    css_class: Optional[str] = Field(None, alias="cssClass")

    list_class: Optional[str] = Field(None, alias="listClass")

    is_default: Optional[str] = Field(None, alias="isDefault")

    status: Optional[str] = Field(None, alias="status")

    create_by: Optional[str] = Field(None, alias="createBy")

    create_time: Optional[datetime] = Field(None, alias="createTime")

    update_by: Optional[str] = Field(None, alias="updateBy")

    update_time: Optional[datetime] = Field(None, alias="updateTime")

    remark: Optional[str] = Field(None, alias="remark")



class SysDictDataCreate(SysDictDataBase):
    pass


class SysDictDataUpdate(SysDictDataBase):
    pass


class SysDictDataDelete(BaseModel):
    ids: List[int] = Field(..., description="字典数据表ID列表")


class PageParams(BaseSchema):
    page_num: int = Field(1, ge=1, alias="pageNum", description="页码")
    page_size: int = Field(10, ge=1, le=100, alias="pageSize", description="每页数量")

    dict_label: Optional[str] = Field(None, alias="dictLabel")

    dict_value: Optional[str] = Field(None, alias="dictValue")

    dict_type: Optional[str] = Field(None, alias="dictType")

    css_class: Optional[str] = Field(None, alias="cssClass")

    list_class: Optional[str] = Field(None, alias="listClass")

    is_default: Optional[str] = Field(None, alias="isDefault")

    status: Optional[str] = Field(None, alias="status")

    create_by: Optional[str] = Field(None, alias="createBy")

    update_by: Optional[str] = Field(None, alias="updateBy")

    remark: Optional[str] = Field(None, alias="remark")
