import os, uuid
from typing import Tuple

STORAGE_DIR = os.environ.get("STORAGE_DIR", "./storage")

def save_local(fileobj, filename) -> Tuple[str,str]:
    os.makedirs(STORAGE_DIR, exist_ok=True)
    uid = f"{uuid.uuid4()}_{filename}"
    path = os.path.join(STORAGE_DIR, uid)
    with open(path, "wb") as f:
        f.write(fileobj.read())
    url = f"/static/{uid}"
    return path, url
