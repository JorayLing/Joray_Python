from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class BaseSchema(BaseModel):
    class Config:
        allow_population_by_field_name = True
        alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))


class SysConfigBase(BaseSchema):

    config_name: Optional[str] = Field(None, alias="configName")

    config_key: Optional[str] = Field(None, alias="configKey")

    config_value: Optional[str] = Field(None, alias="configValue")

    config_type: Optional[str] = Field(None, alias="configType")

    status: Optional[str] = Field(None, alias="status")

    create_by: Optional[str] = Field(None, alias="createBy")

    create_time: Optional[datetime] = Field(None, alias="createTime")

    update_by: Optional[str] = Field(None, alias="updateBy")

    update_time: Optional[datetime] = Field(None, alias="updateTime")

    remark: Optional[str] = Field(None, alias="remark")



class SysConfigCreate(SysConfigBase):
    pass


class SysConfigUpdate(SysConfigBase):
    pass


class SysConfigDelete(BaseModel):
    ids: List[int] = Field(..., description="参数配置表ID列表")


class PageParams(BaseSchema):
    page_num: int = Field(1, ge=1, alias="pageNum", description="页码")
    page_size: int = Field(10, ge=1, le=100, alias="pageSize", description="每页数量")

    config_name: Optional[str] = Field(None, alias="configName")

    config_key: Optional[str] = Field(None, alias="configKey")

    config_value: Optional[str] = Field(None, alias="configValue")

    config_type: Optional[str] = Field(None, alias="configType")

    status: Optional[str] = Field(None, alias="status")

    create_by: Optional[str] = Field(None, alias="createBy")

    update_by: Optional[str] = Field(None, alias="updateBy")

    remark: Optional[str] = Field(None, alias="remark")
