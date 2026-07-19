from pathlib import Path
from uuid import uuid4

from werkzeug.datastructures import FileStorage
from werkzeug.utils import secure_filename


def save_upload(file_storage: FileStorage, upload_folder) -> dict:
    upload_path = Path(upload_folder)
    upload_path.mkdir(parents=True, exist_ok=True)

    original_name = secure_filename(file_storage.filename or "road-image.jpg")
    extension = Path(original_name).suffix.lower() or ".jpg"
    generated_name = f"{uuid4().hex}{extension}"
    file_path = upload_path / generated_name
    file_storage.save(file_path)

    return {
        "file_name": generated_name,
        "original_name": original_name,
        "file_size": file_path.stat().st_size,
        "content_type": file_storage.mimetype or "application/octet-stream",
    }
