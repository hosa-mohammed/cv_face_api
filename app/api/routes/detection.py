from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.face_detector import detect_faces_in_image
from app.schemas.response import FaceDetectionResponse

router = APIRouter()


@router.post("/detect-faces", response_model=FaceDetectionResponse)
async def detect_faces(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Uploaded file must be an image")

    image_bytes = await file.read()
    result = detect_faces_in_image(image_bytes)

    return result