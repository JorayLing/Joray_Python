from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class BaseSchema(BaseModel):
    class Config:
        allow_population_by_field_name = True
        alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))


class SysLogininforBase(BaseSchema):

    user_name: Optional[str] = Field(None, alias="userName")

    ipaddr: Optional[str] = Field(None, alias="ipaddr")

    login_location: Optional[str] = Field(None, alias="loginLocation")

    browser: Optional[str] = Field(None, alias="browser")

    os: Optional[str] = Field(None, alias="os")

    login_status: Optional[str] = Field(None, alias="loginStatus")

    status: Optional[str] = Field(None, alias="status")

    msg: Optional[str] = Field(None, alias="msg")

    login_time: Optional[datetime] = Field(None, alias="loginTime")

    create_by: Optional[str] = Field(None, alias="createBy")

    create_time: Optional[datetime] = Field(None, alias="createTime")

    update_by: Optional[str] = Field(None, alias="updateBy")

    update_time: Optional[datetime] = Field(None, alias="updateTime")



class SysLogininforCreate(SysLogininforBase):
    pass


class SysLogininforUpdate(SysLogininforBase):
    pass


class SysLogininforDelete(BaseModel):
    ids: List[int] = Field(..., description="系统访问记录ID列表")


class PageParams(BaseSchema):
    page_num: int = Field(1, ge=1, alias="pageNum", description="页码")
    page_size: int = Field(10, ge=1, le=100, alias="pageSize", description="每页数量")

    user_name: Optional[str] = Field(None, alias="userName")

    ipaddr: Optional[str] = Field(None, alias="ipaddr")

    login_location: Optional[str] = Field(None, alias="loginLocation")

    browser: Optional[str] = Field(None, alias="browser")

    os: Optional[str] = Field(None, alias="os")

    login_status: Optional[str] = Field(None, alias="loginStatus")

    status: Optional[str] = Field(None, alias="status")

    msg: Optional[str] = Field(None, alias="msg")

    create_by: Optional[str] = Field(None, alias="createBy")

    update_by: Optional[str] = Field(None, alias="updateBy")
