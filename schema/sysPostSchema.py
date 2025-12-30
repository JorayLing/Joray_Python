from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class BaseSchema(BaseModel):
    class Config:
        allow_population_by_field_name = True
        alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))


class SysPostBase(BaseSchema):

    post_code: Optional[str] = Field("", alias="postCode")

    post_name: Optional[str] = Field("", alias="postName")

    post_sort: Optional[int] = Field("", alias="postSort")

    status: Optional[str] = Field("", alias="status")

    use_flag: Optional[str] = Field(None, alias="useFlag")

    create_by: Optional[str] = Field(None, alias="createBy")

    create_time: Optional[datetime] = Field(None, alias="createTime")

    update_by: Optional[str] = Field(None, alias="updateBy")

    update_time: Optional[datetime] = Field(None, alias="updateTime")

    remark: Optional[str] = Field(None, alias="remark")



class SysPostCreate(SysPostBase):
    pass


class SysPostUpdate(SysPostBase):
    pass


class SysPostDelete(BaseModel):
    ids: List[int] = Field(..., description="岗位信息表ID列表")


class PageParams(BaseSchema):
    page_num: int = Field(1, ge=1, alias="pageNum", description="页码")
    page_size: int = Field(10, ge=1, le=100, alias="pageSize", description="每页数量")

    post_code: Optional[str] = Field(None, alias="postCode")

    post_name: Optional[str] = Field(None, alias="postName")

    status: Optional[str] = Field(None, alias="status")

    use_flag: Optional[str] = Field(None, alias="useFlag")

    create_by: Optional[str] = Field(None, alias="createBy")

    update_by: Optional[str] = Field(None, alias="updateBy")

    remark: Optional[str] = Field(None, alias="remark")


class SysPostResponse(SysPostBase):
    post_id: int = Field(..., alias="postId")
