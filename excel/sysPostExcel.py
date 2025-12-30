from utils.excel_util import ExcelUtil
from model.sysPostModel import SysPost
from schema.sysPostSchema import SysPostCreate
from typing import List, Any, Dict, ClassVar
from io import BytesIO
from datetime import datetime


class SysPostExcel:
    # Define export columns
    COLUMNS: ClassVar[List[Dict[str, Any]]] = [

        {"field": "post_code", "title": "岗位编码", "required": True},

        {"field": "post_name", "title": "岗位名称", "required": True},

        {"field": "post_sort", "title": "显示顺序", "required": True},

        {"field": "status", "title": "状态（0正常 2删除）", "required": True},

        {"field": "use_flag", "title": "使用状态（0正常 1停用）", "required": False},

        {"field": "create_by", "title": "创建者", "required": False},

        {"field": "create_time", "title": "创建时间", "required": False},

        {"field": "update_by", "title": "更新者", "required": False},

        {"field": "update_time", "title": "更新时间", "required": False},

        {"field": "remark", "title": "备注", "required": False},

    ]

    @classmethod
    def get_export_columns(cls) -> List[Dict[str, Any]]:
        return [

            {"field": "post_code", "title": "岗位编码"},

            {"field": "post_name", "title": "岗位名称"},

            {"field": "post_sort", "title": "显示顺序"},

            {"field": "status", "title": "状态（0正常 2删除）"},

            {"field": "use_flag", "title": "使用状态（0正常 1停用）"},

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

            "post_code": "example",

            "post_name": "example",

            "post_sort": 1,

            "status": "A",

            "use_flag": "A",

            "create_by": "example",

            "create_time": datetime.now(),

            "update_by": "example",

            "update_time": datetime.now(),

            "remark": "example",

        }]
        return ExcelUtil.create_import_template(
            columns=cls.COLUMNS,
            example_data=example_data,
            sheet_name="岗位信息表导入模板"
        )

    @classmethod
    async def export_data(cls, data: List[Any]) -> BytesIO:
        """Export data"""
        return await ExcelUtil.export_data(
            data=data,
            columns=cls.get_export_columns(),
            sheet_name="岗位信息表数据"
        )

    @classmethod
    def parse_import_data(cls, file: BytesIO) -> List[Dict[str, Any]]:
        """Parse import data"""
        return ExcelUtil.parse_import_data(
            file=file,
            columns=cls.COLUMNS,
            schema_cls=SysPostCreate
        )