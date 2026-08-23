from pydantic import BaseModel


class Course(BaseModel):
    name: str
    instructor: str
    hours: int