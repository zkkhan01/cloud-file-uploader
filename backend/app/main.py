import os
from fastapi import FastAPI, UploadFile, File as F, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from sqlmodel import Session, select
from .db import init_db, get_session
from .models import File
from .storage import save_local

app = FastAPI(title="Cloud File Uploader")
app.mount("/static", StaticFiles(directory=os.environ.get("STORAGE_DIR","./storage")), name="static")

@app.on_event("startup")
def startup(): init_db()

@app.get("/files")
def list_files(session: Session = Depends(get_session)):
    return session.exec(select(File).order_by(File.created_at.desc())).all()

@app.post("/files", status_code=201)
async def upload(file: UploadFile = F(...), session: Session = Depends(get_session)):
    path, url = save_local(file.file, file.filename)
    meta = File(name=file.filename, content_type=file.content_type or "application/octet-stream", url=url)
    session.add(meta); session.commit(); session.refresh(meta)
    return meta

@app.delete("/files/{file_id}", status_code=204)
def delete(file_id: int, session: Session = Depends(get_session)):
    meta = session.get(File, file_id)
    if not meta: raise HTTPException(404, "Not found")
    # remove local file if exists
    try:
        fp = os.path.join(os.environ.get("STORAGE_DIR","./storage"), meta.url.split("/")[-1])
        if os.path.exists(fp): os.remove(fp)
    except Exception: pass
    session.delete(meta); session.commit()
    return None
