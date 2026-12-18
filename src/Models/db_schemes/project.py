from pydantic import BaseModel, Field, validator
from typing import Optional
from bson.objectid import ObjectId

class Project(BaseModel):
    id: Optional[ObjectId] = Field(None, alias="_id")
    project_id: str = Field(..., min_length=1)

    #`@validator()` is also a decorator, but it is not built into Python itself; rather,
    #it is a decorator that belongs to the Pydantic library.
    #Its function is to validate data before it is accepted into the model.

    @validator('project_id')
    def validate_project_id(cls, value):
        if not value.isalnum():
            raise ValueError('project_id must be alphanumeric')
        
        return value

    class Config:
        arbitrary_types_allowed = True
    #  settings indexes for the Project collection in MongoDB. This method returns a list of dictionaries,
    #  where each dictionary defines an index for the collection.
    @classmethod
    def get_indexes(cls):

        return [
            {
                "key": [
                    ("project_id", 1)
                ],
                "name": "project_id_index_1",
                "unique": True
            }
        ]