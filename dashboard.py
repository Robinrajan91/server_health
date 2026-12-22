from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from system_utils import get_system_health

app = FastAPI(title="Server Health Monitor")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def dashboard():
    return FileResponse("static/index.html")

@app.get("/hello")
def hello():
    return {"message": "Server Health Monitor is running"}

@app.get("/metrics")
def metrics():
    return get_system_health()