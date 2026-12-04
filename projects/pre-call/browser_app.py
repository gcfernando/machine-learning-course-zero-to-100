"""Browser entry point for the course's local pre-call model."""
from contextlib import asynccontextmanager

from fastapi import Body, FastAPI, HTTPException, Request
from fastapi.responses import FileResponse

from portable_approval import TRUSTED_SHA256
from service import ROOT, predict, trusted_load


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)
    yield


app = FastAPI(title="Pre-call learning demo", lifespan=lifespan)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "index.html")


@app.post("/predict")
def estimate(request: Request, fields: dict = Body(...)):
    try:
        return predict(request.app.state.model, fields)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

