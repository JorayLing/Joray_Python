from utils.excel_util import ExcelUtil
from model.sysConfigModel import SysConfig
from schema.sysConfigSchema import SysConfigCreate
from typing import List, Any, Dict, ClassVar
from io import BytesIO
from datetime import datetime


class SysConfigExcel:
    # Define export columns
    COLUMNS: ClassVar[List[Dict[str, Any]]] = [

        {"field": "config_name", "title": "参数名称", "required": False},

        {"field": "config_key", "title": "参数键名", "required": False},

        {"field": "config_value", "title": "参数键值", "required": False},

        {"field": "config_type", "title": "系统内置（Y是 N否）", "required": False},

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

            {"field": "config_name", "title": "参数名称"},

            {"field": "config_key", "title": "参数键名"},

            {"field": "config_value", "title": "参数键值"},

            {"field": "config_type", "title": "系统内置（Y是 N否）"},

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

            "config_name": "example",

            "config_key": "example",

            "config_value": "example",

            "config_type": "A",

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
            sheet_name="参数配置表导入模板"
        )

    @classmethod
    async def export_data(cls, data: List[Any]) -> BytesIO:
        """Export data"""
        return await ExcelUtil.export_data(
            data=data,
            columns=cls.get_export_columns(),
            sheet_name="参数配置表数据"
        )

    @classmethod
    def parse_import_data(cls, file: BytesIO) -> List[Dict[str, Any]]:
        """Parse import data"""
        return ExcelUtil.parse_import_data(
            file=file,
            columns=cls.COLUMNS,
            schema_cls=SysConfigCreate
        )