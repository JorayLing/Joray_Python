from datetime import datetime
from typing import List, Tuple
from fastapi import HTTPException, UploadFile
from tortoise.contrib.pydantic import pydantic_model_creator, PydanticModel
from model.sysUserRoleModel import SysUserRole
from schema.sysUserRoleSchema import SysUserRoleCreate, SysUserRoleUpdate, PageParams
from io import BytesIO
from excel.sysUserRoleExcel import SysUserRoleExcel
from tortoise import connections


class PydanticConfig:
    alias_generator = lambda x: ''.join(word.capitalize() if i else word for i, word in enumerate(x.split('_')))
    allow_population_by_field_name = True


SysUserRole_Pydantic = pydantic_model_creator(SysUserRole, name="SysUserRole", config_class=PydanticConfig)


class SysUserRoleService:

    def __init__(self):
        self.model = SysUserRole
        self.excel = SysUserRoleExcel
        self.conn = connections

    async def create(self, data: SysUserRoleCreate, creator: str) -> PydanticModel:
        """Create new record"""
        data_dict = data.dict(exclude_unset=True)
        data_dict["create_by"] = creator
        data_dict["create_time"] = datetime.now()
        data_dict["status"] = '0'

        obj = await self.model.create(**data_dict)
        return await SysUserRole_Pydantic.from_tortoise_orm(obj)

    async def get_by_id(self, id: int) -> PydanticModel:
        """Get record by ID"""
        obj = await self.model.get_or_none(id=id, status='0')
        if not obj:
            raise HTTPException(status_code=404, detail="用户和角色关联表不存在")
        return await SysUserRole_Pydantic.from_tortoise_orm(obj)

    async def update(self, id: int, data: SysUserRoleUpdate, updater: str) -> PydanticModel:
        """Update record"""
        obj = await self.model.get_or_none(id=id, status='0')
        if not obj:
            raise HTTPException(status_code=404, detail="用户和角色关联表不存在")

        update_dict = data.dict(exclude_unset=True)
        update_dict["update_by"] = updater
        update_dict["update_time"] = datetime.now()

        await obj.update_from_dict(update_dict).save()
        return await SysUserRole_Pydantic.from_tortoise_orm(obj)

    async def delete(self, ids: List[int], updater: str) -> int:
        """Batch delete records"""
        update_data = {
            "status": '2',
            "update_by": updater,
            "update_time": datetime.now()
        }
        count = await self.model.filter(id__in=ids, status='0').update(**update_data)
        return count

    async def get_page(self, params: PageParams) -> tuple[list[PydanticModel], int]:
        """Get page list"""
        query = self.model.filter(status='0')

        # Build query conditions

        if params.create_by:
            query = query.filter(create_by__icontains=params.create_by)

        if params.update_by:
            query = query.filter(update_by__icontains=params.update_by)

        if params.status:
            query = query.filter(status__icontains=params.status)

        total = await query.count()

        records = await query.offset((params.page_num - 1) * params.page_size).limit(params.page_size).order_by(
            "-create_time")

        return [await SysUserRole_Pydantic.from_tortoise_orm(record) for record in records], total

    async def export_excel(self) -> BytesIO:
        """Export all data to Excel"""
        records = await self.model.filter(status='0').all()
        return await self.excel.export_data(records)

    def get_import_template(self) -> BytesIO:
        """Get import template"""
        return self.excel.get_import_template()

    async def import_data(self, file: UploadFile, creator: str) -> Tuple[int, List[str]]:
        """Import data"""
        content = await file.read()
        file_bytes = BytesIO(content)

        try:
            data_list = self.excel.parse_import_data(file_bytes)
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

                await self.model.create(**item_data)
                success_count += 1

            except Exception as e:
                error_msgs.append(f"第{index}行: {str(e)}")

        return success_count, error_msgs

    async def batch_create_by_roles(self, user_id: int, role_id_list: List[int], creator: str) -> List[PydanticModel]:
        """
        Batch create user-role associations for one user with multiple roles

        Args:
            user_id: The ID of the user
            role_id_list: List of role IDs to associate with the user
            creator: The creator of these associations

        Returns:
            List of created user-role association records
        """
        current_time = datetime.now()
        created_records = []

        # Prepare base data dictionary
        base_data = {
            "user_id": user_id,
            "create_by": creator,
            "create_time": current_time,
            "status": '0'
        }

        # Create records for each role ID
        for role_id in role_id_list:
            data = base_data.copy()
            data["role_id"] = role_id
            obj = await self.model.create(**data)
            created_records.append(await SysUserRole_Pydantic.from_tortoise_orm(obj))

        return created_records

    async def batch_create_by_users(self, role_id: int, user_id_list: List[int], creator: str) -> List[PydanticModel]:
        """
        Batch create user-role associations for multiple users with one role

        Args:
            role_id: The ID of the role
            user_id_list: List of user IDs to associate with the role
            creator: The creator of these associations

        Returns:
            List of created user-role association records
        """
        current_time = datetime.now()
        created_records = []

        # Prepare base data dictionary
        base_data = {
            "role_id": role_id,
            "create_by": creator,
            "create_time": current_time,
            "status": '0'
        }

        # Create records for each user ID
        for user_id in user_id_list:
            data = base_data.copy()
            data["user_id"] = user_id
            obj = await self.model.create(**data)
            created_records.append(await SysUserRole_Pydantic.from_tortoise_orm(obj))

        return created_records

    async def find_user_id_list_by_role_id(self, role_id: int):
        return await self.model.filter(role_id=role_id).values_list('user_id', flat=True)

    async def cancel_auth_by_user(self, role_id: int, user_id: int):
        await self.model.filter(role_id=role_id, user_id=user_id).delete()

    async def cancel_auth_by_user_ids(self, role_id: int, user_ids: str):
        user_id_list = [int(user_id.strip()) for user_id in user_ids.split(",")]
        await self.model.filter(role_id=role_id, user_id__in=user_id_list).delete()
