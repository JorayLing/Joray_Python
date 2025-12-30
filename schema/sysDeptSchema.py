from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class BaseSchema(BaseModel):
    class Config:
        allow_population_by_field_name = True
        alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))


class SysDeptBase(BaseSchema):

    parent_id: Optional[int] = Field(None, alias="parentId")

    ancestors: Optional[str] = Field(None, alias="ancestors")

    dept_name: Optional[str] = Field(None, alias="deptName")

    order_num: Optional[int] = Field(None, alias="orderNum")

    leader: Optional[str] = Field(None, alias="leader")

    phone: Optional[str] = Field(None, alias="phone")

    email: Optional[str] = Field(None, alias="email")

    status: Optional[str] = Field(None, alias="status")

    use_flag: Optional[str] = Field(None, alias="useFlag")

    create_by: Optional[str] = Field(None, alias="createBy")

    create_time: Optional[datetime] = Field(None, alias="createTime")

    update_by: Optional[str] = Field(None, alias="updateBy")

    update_time: Optional[datetime] = Field(None, alias="updateTime")


class SysDeptCreate(SysDeptBase):
    pass


class SysDeptUpdate(SysDeptBase):
    pass


class SysDeptDelete(BaseModel):
    ids: List[int] = Field(..., description="部门表ID列表")


class PageParams(BaseSchema):
    page_num: int = Field(1, ge=1, alias="pageNum", description="页码")
    page_size: int = Field(10, ge=1, le=100, alias="pageSize", description="每页数量")

    ancestors: Optional[str] = Field(None, alias="ancestors")

    dept_name: Optional[str] = Field(None, alias="deptName")

    leader: Optional[str] = Field(None, alias="leader")

    phone: Optional[str] = Field(None, alias="phone")

    email: Optional[str] = Field(None, alias="email")

    status: Optional[str] = Field(None, alias="status")

    use_flag: Optional[str] = Field(None, alias="useFlag")

    create_by: Optional[str] = Field(None, alias="createBy")

    update_by: Optional[str] = Field(None, alias="updateBy")
