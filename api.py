#Framework: FastAPI
from fastapi import FastAPI
from system_utils import get_system_health
app = FastAPI(title=" utility API")

@app.get('/hello')
def hello():
    return {"message": "hi iam Robin Rajan"}

@app.get('/metrics')
def metrics():
    """
    this shows the system information
    """
    return get_system_health()