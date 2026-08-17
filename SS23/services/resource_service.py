from fastapi import HTTPException, status
from data.data import resources

def get_all_resources(current_user):
    if current_user["role"] == "admin":
        return resources
    return [
        resource
        for resource in resources
        if resource["is_published"] is True
    ]

def get_resource_by_id(resource_id: int, current_user):
    for resource in resources:
        if resource["id"] == resource_id:
            # User không được xem resource chưa publish
            if (current_user["role"] == "user" and resource["is_published"] is False):
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Resource không tồn tại"
                )
            return resource

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Resource không tồn tại"
    )

def create_resource(data, current_user):
    if len(resources) == 0:
        new_id = 1
    else:
        new_id = max(resource["id"] for resource in resources) + 1

    new_resource = {
        "id": new_id,
        "title": data.title,
        "description": data.description,
        "url": str(data.url),
        "is_published": False,
        "created_by": current_user["username"]
    }

    resources.append(new_resource)

    return new_resource

def publish_resource(resource_id: int):
    for resource in resources:
        if resource["id"] == resource_id:
            resource["is_published"] = True
            return resource
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Resource không tồn tại"
    )

def delete_resource(resource_id: int):
    for index, resource in enumerate(resources):
        if resource["id"] == resource_id:
            return resources.pop(index)

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Resource không tồn tại"
    )