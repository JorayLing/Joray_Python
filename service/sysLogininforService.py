from datetime import datetime
from typing import List, Tuple
from fastapi import HTTPException, UploadFile
from tortoise.contrib.pydantic import pydantic_model_creator
from model.sysLogininforModel import SysLogininfor
from schema.sysLogininforSchema import SysLogininforCreate, SysLogininforUpdate, PageParams
from io import BytesIO
from excel.sysLogininforExcel import SysLogininforExcel


class PydanticConfig:
    alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))
    allow_population_by_field_name = True


SysLogininfor_Pydantic = pydantic_model_creator(SysLogininfor, name="SysLogininfor", config_class=PydanticConfig)


class SysLogininforService:
    @staticmethod
    async def create(data: SysLogininforCreate, creator: str) -> SysLogininfor:
        """Create new record"""
        data_dict = data.dict(exclude_unset=True)
        data_dict["create_by"] = creator
        data_dict["create_time"] = datetime.now()
        data_dict["status"] = '0'

        obj = await SysLogininfor.create(**data_dict)
        return await SysLogininfor_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def get_by_id(id: int) -> SysLogininfor:
        """Get record by ID"""
        obj = await SysLogininfor.get_or_none(info_id=id, status='0')
        if not obj:
            raise HTTPException(status_code=404, detail="系统访问记录不存在")
        return await SysLogininfor_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def update(id: int, data: SysLogininforUpdate, updater: str) -> SysLogininfor:
        """Update record"""
        obj = await SysLogininfor.get_or_none(info_id=id, status='0')
        if not obj:
            raise HTTPException(status_code=404, detail="系统访问记录不存在")

        update_dict = data.dict(exclude_unset=True)
        update_dict["update_by"] = updater
        update_dict["update_time"] = datetime.now()

        await obj.update_from_dict(update_dict).save()
        return await SysLogininfor_Pydantic.from_tortoise_orm(obj)

    @staticmethod
    async def delete(ids: List[int], updater: str) -> int:
        """Batch delete records"""
        update_data = {
            "status": '2',
            "update_by": updater,
            "update_time": datetime.now()
        }
        count = await SysLogininfor.filter(info_id__in=ids, status='0').update(**update_data)
        return count

    @staticmethod
    async def get_page(params: PageParams) -> Tuple[List[SysLogininfor], int]:
        """Get page list"""
        query = SysLogininfor.filter(status='0')

        # Build query conditions

        if params.user_name:
            query = query.filter(user_name__icontains=params.user_name)

        if params.ipaddr:
            query = query.filter(ipaddr__icontains=params.ipaddr)

        if params.login_location:
            query = query.filter(login_location__icontains=params.login_location)

        if params.browser:
            query = query.filter(browser__icontains=params.browser)

        if params.os:
            query = query.filter(os__icontains=params.os)

        if params.login_status:
            query = query.filter(login_status__icontains=params.login_status)

        if params.status:
            query = query.filter(status__icontains=params.status)

        if params.msg:
            query = query.filter(msg__icontains=params.msg)

        if params.create_by:
            query = query.filter(create_by__icontains=params.create_by)

        if params.update_by:
            query = query.filter(update_by__icontains=params.update_by)


        total = await query.count()

        records = await query.offset((params.page_num - 1) * params.page_size)             .limit(params.page_size)             .order_by("-create_time")

        return [await SysLogininfor_Pydantic.from_tortoise_orm(record) for record in records], total

    @staticmethod
    async def export_excel() -> BytesIO:
        """Export all data to Excel"""
        records = await SysLogininfor.filter(status='0').all()
        return await SysLogininforExcel.export_data(records)

    @staticmethod
    def get_import_template() -> BytesIO:
        """Get import template"""
        return SysLogininforExcel.get_import_template()

    @staticmethod
    async def import_data(file: UploadFile, creator: str) -> Tuple[int, List[str]]:
        """Import data"""
        content = await file.read()
        file_bytes = BytesIO(content)

        try:
            data_list = SysLogininforExcel.parse_import_data(file_bytes)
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

                await SysLogininfor.create(**item_data)
                success_count += 1

            except Exception as e:
                error_msgs.append(f"第{index}行: {str(e)}")

        return success_count, error_msgs