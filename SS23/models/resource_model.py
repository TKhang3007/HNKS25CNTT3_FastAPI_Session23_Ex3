from pydantic import BaseModel

class ResourceModel(BaseModel):
    id: int
    title: str
    description: str
    url: str
    is_published: bool
    created_by: str