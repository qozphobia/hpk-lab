from fastapi import APIRouter, File, HTTPException, UploadFile

from .service import StorageService

router = APIRouter(prefix="/storage", tags=["Azure Blob Storage"])
service = StorageService()


@router.post("/files")
def upload_file(file: UploadFile = File(...)):
    filename = service.upload_file(file)
    return {"message": f"File '{filename}' successfully uploaded"}


@router.get("/files")
def list_files():
    return {"files": service.list_files()}


@router.get("/files/{filename}")
def download_file(filename: str):
    try:
        return {"filename": filename, "content": service.download_file(filename)}
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/files/{filename}")
def delete_file(filename: str):
    try:
        service.delete_file(filename)
        return {"message": f"File '{filename}' successfully deleted"}
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
