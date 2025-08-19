


from fastapi import HTTPException
from fastapi.responses import FileResponse
from commonPyLib.helpers.file import AppFolderPath, FileHelper

def getPredictionImg(imgID: str) -> FileResponse:
    try:
        return FileResponse(f"{AppFolderPath.mlChart.prodImgs}/{imgID}", media_type="image/png")
    except Exception as e:
        raise HTTPException(status_code=404, detail="No Image Found")