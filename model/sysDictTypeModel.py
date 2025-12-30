from tortoise import fields
from datetime import datetime
from .base import BaseModel, TimestampMixin


class SysDictType(BaseModel, TimestampMixin):
    """字典类型表"""

    dict_id = fields.IntField(pk=True, description="字典主键")

    dict_name = fields.CharField(max_length=100, null=True, description="字典名称")

    dict_type = fields.CharField(max_length=100, null=True, description="字典类型")

    status = fields.CharField(max_length=1, null=True, description="状态（0正常 2删除）")

    create_by = fields.CharField(max_length=64, null=True, description="创建者")

    create_time = fields.DatetimeField(null=True, description="创建时间")

    update_by = fields.CharField(max_length=64, null=True, description="更新者")

    update_time = fields.DatetimeField(null=True, description="更新时间")

    remark = fields.CharField(max_length=500, null=True, description="备注")

    class Meta:
        table = "sys_dict_type"

    def __str__(self):
        return f"{self.dict_id}"