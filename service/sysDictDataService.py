from datetime import datetime
from typing import List, Tuple
from fastapi import HTTPException, UploadFile
from tortoise.contrib.pydantic import pydantic_model_creator, PydanticModel
from model.sysDictDataModel import SysDictData
from schema.sysDictDataSchema import SysDictDataCreate, SysDictDataUpdate, PageParams
from io import BytesIO
from excel.sysDictDataExcel import SysDictDataExcel


class PydanticConfig:
    alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))
    allow_population_by_field_name = True


SysDictData_Pydantic = pydantic_model_creator(SysDictData, name="SysDictData", config_class=PydanticConfig)


class SysDictDataService:
    @staticmethod
    async def create(data: SysDictDataCreate, creator: str) -> SysDictData:
        """Create new record"""
        data_dict = data.dict(exclude_unset=True)
        data_dict["create_by"] = creator
        data_dict["create_time"] = datetime.now()
        data_dict["status"] = '0'

        obj = await SysDictData.create(**data_dict)
        return await SysDictData_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def get_by_id(id: int) -> SysDictData:
        """Get record by ID"""
        obj = await SysDictData.get_or_none(dict_code=id, status='0')
        if not obj:
            raise HTTPException(status_code=404, detail="字典数据表不存在")
        return await SysDictData_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def update(id: int, data: SysDictDataUpdate, updater: str) -> SysDictData:
        """Update record"""
        obj = await SysDictData.get_or_none(dict_code=id, status='0')
        if not obj:
            raise HTTPException(status_code=404, detail="字典数据表不存在")

        update_dict = data.dict(exclude_unset=True)
        update_dict["update_by"] = updater
        update_dict["update_time"] = datetime.now()

        await obj.update_from_dict(update_dict).save()
        return await SysDictData_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def delete(ids: List[int], updater: str) -> int:
        """Batch delete records"""
        update_data = {
            "status": '2',
            "update_by": updater,
            "update_time": datetime.now()
        }
        count = await SysDictData.filter(dict_code__in=ids, status='0').update(**update_data)
        return count

    @staticmethod
    async def get_page(params: PageParams) -> Tuple[List[SysDictData], int]:
        """Get page list"""
        query = SysDictData.filter(status='0')

        # Build query conditions

        if params.dict_label:
            query = query.filter(dict_label__icontains=params.dict_label)

        if params.dict_value:
            query = query.filter(dict_value__icontains=params.dict_value)

        if params.dict_type:
            query = query.filter(dict_type__icontains=params.dict_type)

        if params.css_class:
            query = query.filter(css_class__icontains=params.css_class)

        if params.list_class:
            query = query.filter(list_class__icontains=params.list_class)

        if params.is_default:
            query = query.filter(is_default__icontains=params.is_default)

        if params.status:
            query = query.filter(status__icontains=params.status)

        if params.create_by:
            query = query.filter(create_by__icontains=params.create_by)

        if params.update_by:
            query = query.filter(update_by__icontains=params.update_by)

        if params.remark:
            query = query.filter(remark__icontains=params.remark)


        total = await query.count()

        records = await query.offset((params.page_num - 1) * params.page_size)             .limit(params.page_size)             .order_by("dict_sort")

        return [await SysDictData_Pydantic.from_tortoise_orm(record) for record in records], total

    @staticmethod
    async def export_excel() -> BytesIO:
        """Export all data to Excel"""
        records = await SysDictData.filter(status='0').all()
        return await SysDictDataExcel.export_data(records)

    @staticmethod
    def get_import_template() -> BytesIO:
        """Get import template"""
        return SysDictDataExcel.get_import_template()

    @staticmethod
    async def import_data(file: UploadFile, creator: str) -> Tuple[int, List[str]]:
        """Import data"""
        content = await file.read()
        file_bytes = BytesIO(content)

        try:
            data_list = SysDictDataExcel.parse_import_data(file_bytes)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        except Exception as e:
            raise HTTPException(status_code=400, detail="Excel文件格式错误")

        success_count = 0
        error_msgs = []

        for index, item_data in enumerate(data_list, start=1):
            try:
                item_data['create_by'] = creator
                item_data['create_time'] = datetime.now()
                item_data['status'] = '0'

                await SysDictData.create(**item_data)
                success_count += 1

            except Exception as e:
                error_msgs.append(f"第{index}行: {str(e)}")

        return success_count, error_msgs

    @staticmethod
    async def get_list_by_type(dict_type: str) -> list[PydanticModel]:
        if dict_type is None:
            return []

        result_list = await SysDictData.filter(status='0', dict_type=dict_type).all()
        return [await SysDictData_Pydantic.from_tortoise_orm(record) for record in result_list]
    pass
