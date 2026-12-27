from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
import streamlink
from streamlink.exceptions import StreamlinkError, PluginError, NoPluginError
from typing import Optional

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DEPRECATION_PAYLOAD = {
    "code": "BACKEND_DEPRECATED",
    "message": "This backend is discontinued. Processing now runs locally in the app.",
    "actions": [
        {
            "id": "update_fdroid",
            "label": "Update app in F-droid",
            "url": "fdroid://invalid-url",  # URL inválida intencional
            "enabled": False,
        }
    ],
}

class CreaTVRequest(BaseModel):
    platform: Optional[str] = None
    creator: Optional[str] = None
    direct_url: Optional[str] = None

@app.get("/youtube-player", response_class=FileResponse)
def get_youtube_player():
    return FileResponse("StreamYT.html")

@app.post("/stream-link")
def get_stream_url(data: CreaTVRequest):
    # Si quieres que SIEMPRE devuelva el aviso y corte el tráfico viejo:
    raise HTTPException(status_code=426, detail=DEPRECATION_PAYLOAD)

"""
@app.middleware("http")
async def deprecation_middleware(request: Request, call_next):
    return JSONResponse(
        status_code=426,
        headers={"Upgrade": "app-local-v2"},
        content=DEPRECATION_PAYLOAD,
    )
"""
