import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_upload_list_delete(tmp_path, monkeypatch):
    monkeypatch.setenv("STORAGE_DIR", str(tmp_path))
    async with AsyncClient(app=app, base_url="http://t") as ac:
        files = {"file": ("hello.txt", b"hi", "text/plain")}
        r = await ac.post("/files", files=files); assert r.status_code == 201
        fid = r.json()["id"]
        r = await ac.get("/files"); assert r.status_code == 200
        r = await ac.delete(f"/files/{fid}"); assert r.status_code == 204
