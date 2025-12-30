from utils.excel_util import ExcelUtil
from model.sysNoticeModel import SysNotice
from schema.sysNoticeSchema import SysNoticeCreate
from typing import List, Any, Dict, ClassVar
from io import BytesIO
from datetime import datetime


class SysNoticeExcel:
    # Define export columns
    COLUMNS: ClassVar[List[Dict[str, Any]]] = [

        {"field": "notice_title", "title": "公告标题", "required": True},

        {"field": "notice_type", "title": "公告类型（1通知 2公告）", "required": True},

        {"field": "notice_content", "title": "公告内容", "required": False},

        {"field": "status", "title": "状态（0正常 2删除）", "required": False},

        {"field": "create_by", "title": "创建者", "required": False},

        {"field": "create_time", "title": "创建时间", "required": False},

        {"field": "update_by", "title": "更新者", "required": False},

        {"field": "update_time", "title": "更新时间", "required": False},

        {"field": "remark", "title": "备注", "required": False},

    ]

    @classmethod
    def get_export_columns(cls) -> List[Dict[str, Any]]:
        return [

            {"field": "notice_title", "title": "公告标题"},

            {"field": "notice_type", "title": "公告类型（1通知 2公告）"},

            {"field": "notice_content", "title": "公告内容"},

            {"field": "status", "title": "状态（0正常 2删除）"},

            {"field": "create_by", "title": "创建者"},

            {"field": "create_time", "title": "创建时间"},

            {"field": "update_by", "title": "更新者"},

            {"field": "update_time", "title": "更新时间"},

            {"field": "remark", "title": "备注"},

        ]

    @classmethod
    def get_import_template(cls) -> BytesIO:
        """Get import template"""
        example_data = [{

            "notice_title": "example",

            "notice_type": "A",

            "notice_content": "example",

            "status": "A",

            "create_by": "example",

            "create_time": datetime.now(),

            "update_by": "example",

            "update_time": datetime.now(),

            "remark": "example",

        }]
        return ExcelUtil.create_import_template(
            columns=cls.COLUMNS,
            example_data=example_data,
            sheet_name="通知公告表导入模板"
        )

    @classmethod
    async def export_data(cls, data: List[Any]) -> BytesIO:
        """Export data"""
        return await ExcelUtil.export_data(
            data=data,
            columns=cls.get_export_columns(),
            sheet_name="通知公告表数据"
        )

    @classmethod
    def parse_import_data(cls, file: BytesIO) -> List[Dict[str, Any]]:
        """Parse import data"""
        return ExcelUtil.parse_import_data(
            file=file,
            columns=cls.COLUMNS,
            schema_cls=SysNoticeCreate
        )