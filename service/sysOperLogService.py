from datetime import datetime
from typing import List, Tuple
from fastapi import HTTPException, UploadFile
from tortoise.contrib.pydantic import pydantic_model_creator
from model.sysOperLogModel import SysOperLog
from schema.sysOperLogSchema import SysOperLogCreate, SysOperLogUpdate, PageParams
from io import BytesIO
from excel.sysOperLogExcel import SysOperLogExcel


class PydanticConfig:
    alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))
    allow_population_by_field_name = True


SysOperLog_Pydantic = pydantic_model_creator(SysOperLog, name="SysOperLog", config_class=PydanticConfig)


class SysOperLogService:
    @staticmethod
    async def create(data: SysOperLogCreate, creator: str) -> SysOperLog:
        """Create new record"""
        data_dict = data.dict(exclude_unset=True)
        data_dict["create_by"] = creator
        data_dict["create_time"] = datetime.now()
        data_dict["status"] = '0'

        obj = await SysOperLog.create(**data_dict)
        return await SysOperLog_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def get_by_id(id: int) -> SysOperLog:
        """Get record by ID"""
        obj = await SysOperLog.get_or_none(oper_id=id, status='0')
        if not obj:
            raise HTTPException(status_code=404, detail="操作日志记录不存在")
        return await SysOperLog_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def update(id: int, data: SysOperLogUpdate, updater: str) -> SysOperLog:
        """Update record"""
        obj = await SysOperLog.get_or_none(oper_id=id, status='0')
        if not obj:
            raise HTTPException(status_code=404, detail="操作日志记录不存在")

        update_dict = data.dict(exclude_unset=True)
        update_dict["update_by"] = updater
        update_dict["update_time"] = datetime.now()

        await obj.update_from_dict(update_dict).save()
        return await SysOperLog_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def delete(ids: List[int], updater: str) -> int:
        """Batch delete records"""
        update_data = {
            "status": '2',
            "update_by": updater,
            "update_time": datetime.now()
        }
        count = await SysOperLog.filter(oper_id__in=ids, status='0').update(**update_data)
        return count

    @staticmethod
    async def get_page(params: PageParams) -> Tuple[List[SysOperLog], int]:
        """Get page list"""
        query = SysOperLog.filter(status='0')

        # Build query conditions

        if params.title:
            query = query.filter(title__icontains=params.title)

        if params.method:
            query = query.filter(method__icontains=params.method)

        if params.request_method:
            query = query.filter(request_method__icontains=params.request_method)

        if params.oper_name:
            query = query.filter(oper_name__icontains=params.oper_name)

        if params.dept_name:
            query = query.filter(dept_name__icontains=params.dept_name)

        if params.oper_url:
            query = query.filter(oper_url__icontains=params.oper_url)

        if params.oper_ip:
            query = query.filter(oper_ip__icontains=params.oper_ip)

        if params.oper_location:
            query = query.filter(oper_location__icontains=params.oper_location)

        if params.oper_param:
            query = query.filter(oper_param__icontains=params.oper_param)

        if params.json_result:
            query = query.filter(json_result__icontains=params.json_result)

        if params.status:
            query = query.filter(status__icontains=params.status)

        if params.error_msg:
            query = query.filter(error_msg__icontains=params.error_msg)

        if params.create_by:
            query = query.filter(create_by__icontains=params.create_by)

        if params.update_by:
            query = query.filter(update_by__icontains=params.update_by)

        if params.remark:
            query = query.filter(remark__icontains=params.remark)


        total = await query.count()

        records = await query.offset((params.page_num - 1) * params.page_size)             .limit(params.page_size)             .order_by("-create_time")

        return [await SysOperLog_Pydantic.from_tortoise_orm(record) for record in records], total

    @staticmethod
    async def export_excel() -> BytesIO:
        """Export all data to Excel"""
        records = await SysOperLog.filter(status='0').all()
        return await SysOperLogExcel.export_data(records)

    @staticmethod
    def get_import_template() -> BytesIO:
        """Get import template"""
        return SysOperLogExcel.get_import_template()

    @staticmethod
    async def import_data(file: UploadFile, creator: str) -> Tuple[int, List[str]]:
        """Import data"""
        content = await file.read()
        file_bytes = BytesIO(content)

        try:
            data_list = SysOperLogExcel.parse_import_data(file_bytes)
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

                await SysOperLog.create(**item_data)
                success_count += 1

            except Exception as e:
                error_msgs.append(f"第{index}行: {str(e)}")

        return success_count, error_msgs