from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from app.supabase_client import (
    supabase
)

router = APIRouter()

@router.post("/upload")

async def upload_media(
    file: UploadFile = File(...)
):

    contents = await file.read()

    file_path = f"chat-media/{file.filename}"

    supabase.storage.from_(
        "quickhire-media"
    ).upload(
        file_path,
        contents
    )

    signed_url = (
    supabase.storage.from_(
        "quickhire-media"
    ).create_signed_url(
        file_path,
        3600
    )
)
    return {
    "message": "Uploaded",
    "path": file_path,
    "url": signed_url
}