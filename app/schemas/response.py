from pydantic import BaseModel
from typing import List


class FaceBox(BaseModel):
    x: int
    y: int
    w: int
    h: int


class FaceDetectionResponse(BaseModel):
    message: str
    faces_count: int
    faces: List[FaceBox]