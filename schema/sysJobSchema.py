from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class BaseSchema(BaseModel):
    class Config:
        allow_population_by_field_name = True
        alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))


class SysJobBase(BaseSchema):

    invoke_target: Optional[str] = Field("", alias="invokeTarget")

    cron_expression: Optional[str] = Field(None, alias="cronExpression")

    misfire_policy: Optional[str] = Field(None, alias="misfirePolicy")

    concurrent: Optional[str] = Field(None, alias="concurrent")

    job_status: Optional[str] = Field(None, alias="jobStatus")

    status: Optional[str] = Field(None, alias="status")

    create_by: Optional[str] = Field(None, alias="createBy")

    create_time: Optional[datetime] = Field(None, alias="createTime")

    update_by: Optional[str] = Field(None, alias="updateBy")

    update_time: Optional[datetime] = Field(None, alias="updateTime")

    remark: Optional[str] = Field(None, alias="remark")


class SysJobCreate(SysJobBase):
    pass


class SysJobUpdate(SysJobBase):
    pass


class SysJobDelete(BaseModel):
    ids: List[int] = Field(..., description="定时任务调度表ID列表")


class PageParams(BaseSchema):
    page_num: int = Field(1, ge=1, alias="pageNum", description="页码")
    page_size: int = Field(10, ge=1, le=100, alias="pageSize", description="每页数量")

    invoke_target: Optional[str] = Field(None, alias="invokeTarget")

    cron_expression: Optional[str] = Field(None, alias="cronExpression")

    misfire_policy: Optional[str] = Field(None, alias="misfirePolicy")

    concurrent: Optional[str] = Field(None, alias="concurrent")

    job_status: Optional[str] = Field(None, alias="jobStatus")

    status: Optional[str] = Field(None, alias="status")

    create_by: Optional[str] = Field(None, alias="createBy")

    update_by: Optional[str] = Field(None, alias="updateBy")

    remark: Optional[str] = Field(None, alias="remark")

    job_name: Optional[str] = Field(None, alias="jobName")

    job_group: Optional[str] = Field(None, alias="jobGroup")


class SysJobRun(BaseSchema):
    job_id: Optional[int] = Field(None, alias="jobId")
    job_group: Optional[str] = Field(None, alias="jobStatus")


class SysJobChange(BaseSchema):
    job_id: Optional[int] = Field(None, alias="jobId")
    job_status: Optional[str] = Field(None, alias="jobStatus")
