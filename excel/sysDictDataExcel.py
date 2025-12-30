from utils.excel_util import ExcelUtil
from model.sysDictDataModel import SysDictData
from schema.sysDictDataSchema import SysDictDataCreate
from typing import List, Any, Dict, ClassVar
from io import BytesIO
from datetime import datetime


class SysDictDataExcel:
    # Define export columns
    COLUMNS: ClassVar[List[Dict[str, Any]]] = [

        {"field": "dict_sort", "title": "字典排序", "required": False},

        {"field": "dict_label", "title": "字典标签", "required": False},

        {"field": "dict_value", "title": "字典键值", "required": False},

        {"field": "dict_type", "title": "字典类型", "required": False},

        {"field": "css_class", "title": "样式属性（其他样式扩展）", "required": False},

        {"field": "list_class", "title": "表格回显样式", "required": False},

        {"field": "is_default", "title": "是否默认（Y是 N否）", "required": False},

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

            {"field": "dict_sort", "title": "字典排序"},

            {"field": "dict_label", "title": "字典标签"},

            {"field": "dict_value", "title": "字典键值"},

            {"field": "dict_type", "title": "字典类型"},

            {"field": "css_class", "title": "样式属性（其他样式扩展）"},

            {"field": "list_class", "title": "表格回显样式"},

            {"field": "is_default", "title": "是否默认（Y是 N否）"},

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

            "dict_sort": 1,

            "dict_label": "example",

            "dict_value": "example",

            "dict_type": "example",

            "css_class": "example",

            "list_class": "example",

            "is_default": "A",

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
            sheet_name="字典数据表导入模板"
        )

    @classmethod
    async def export_data(cls, data: List[Any]) -> BytesIO:
        """Export data"""
        return await ExcelUtil.export_data(
            data=data,
            columns=cls.get_export_columns(),
            sheet_name="字典数据表数据"
        )

    @classmethod
    def parse_import_data(cls, file: BytesIO) -> List[Dict[str, Any]]:
        """Parse import data"""
        return ExcelUtil.parse_import_data(
            file=file,
            columns=cls.COLUMNS,
            schema_cls=SysDictDataCreate
        )