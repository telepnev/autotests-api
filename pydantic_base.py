"""
{
  "courses": [
    {
      "id": "string",
      "title": "string",
      "maxScore": 0,
      "minScore": 0,
      "description": "string",
      "previewFile": {
        "id": "string",
        "filename": "string",
        "directory": "string",
        "url": "https://example.com/"
      },
      "estimatedTime": "string",
      "createdByUser": {
        "id": "string",
        "email": "user@example.com",
        "lastName": "string",
        "firstName": "string",
        "middleName": "string"
      }
    }
  ]
}
"""
from typing import List

from pydantic import BaseModel, EmailStr, HttpUrl, Field


class FileSchema(BaseModel):
    id: str
    filename: str
    directory: str
    url: HttpUrl


class UserSchema(BaseModel):
    id: str
    email: EmailStr
    last_name: str = Field(..., alias="lastName")
    first_name: str = Field(..., alias="firstName")
    middle_name: str = Field(..., alias="middleName")


class CourseSchema(BaseModel):
    id: str
    title: str
    max_score: int = Field(..., ge=0, alias="maxScore")
    min_score: int = Field(..., ge=0, alias="minScore")
    description: str
    previewFile: FileSchema
    estimatedTime: str
    createdByUser: UserSchema


class CoursesResponseSchema(BaseModel):
    courses: List[CourseSchema]


data = {
    "courses": [
        {
            "id": "c1",
            "title": "Python Basics",
            "maxScore": 100,
            "minScore": 60,
            "description": "Intro course",
            "previewFile": {
                "id": "f1",
                "filename": "preview.png",
                "directory": "/previews",
                "url": "https://example.com/preview.png",
            },
            "estimatedTime": "2h",
            "createdByUser": {
                "id": "u1",
                "email": "user@example.com",
                "lastName": "Ivanov",
                "firstName": "Ivan",
                "middleName": "Ivanovich",
            },
        }
    ]
}

response = CoursesResponseSchema.model_validate(data)
print(response.courses[0].previewFile.url)  # https://example.com/preview.png

data_json = """
{
    "courses": [
        {
            "id": "c1",
            "title": "Python Basics",
            "maxScore": 100,
            "minScore": 60,
            "description": "Intro course",
            "previewFile": {
                "id": "f1",
                "filename": "preview.png",
                "directory": "/previews",
                "url": "https://example.com/preview.png"
            },
            "estimatedTime": "2h",
            "createdByUser": {
                "id": "u1",
                "email": "user@example.com",
                "lastName": "Ivanov",
                "firstName": "Ivan",
                "middleName": "Ivanovich"
            }
        }
    ]
}
"""

#data_json_model = CourseSchema.model_validate_json(data_json)
