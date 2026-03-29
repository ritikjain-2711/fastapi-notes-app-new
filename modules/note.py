from pydantic import BaseModel


class Notes(BaseModel):
    Title : str
    Desc : str
    Important: bool = None