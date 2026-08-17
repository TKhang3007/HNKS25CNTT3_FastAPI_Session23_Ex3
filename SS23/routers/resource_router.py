from fastapi import APIRouter, Depends
from schemas.resource_schema import ResourceCreate
from dependencies.auth_dependency import get_current_user, get_current_admin
from services.resource_service import get_all_resources, get_resource_by_id, create_resource, publish_resource, delete_resource

router = APIRouter(prefix="/resources", tags=["Resources"])

@router.get("")
def get_resources(current_user: dict = Depends(get_current_user)):
    return get_all_resources(current_user)

@router.get("/{resource_id}")
def get_resource(resource_id: int, current_user: dict = Depends(get_current_user)):
    return get_resource_by_id(resource_id, current_user)

@router.post("")
def add_resource(data: ResourceCreate, current_user: dict = Depends(get_current_admin)):
    resource = create_resource(data, current_user)
    return {
        "message": "Tạo tài nguyên thành công",
        "data": resource
    }

@router.patch("/{resource_id}/publish")
def publish(resource_id: int, current_user: dict = Depends(get_current_admin)):
    resource = publish_resource(resource_id)
    return {
        "message": "Publish tài nguyên thành công",
        "data": resource
    }

@router.delete("/{resource_id}")
def delete(resource_id: int, current_user: dict = Depends(get_current_admin)):
    resource = delete_resource(resource_id)
    return {
        "message": "Xóa tài nguyên thành công",
        "data": resource
    }