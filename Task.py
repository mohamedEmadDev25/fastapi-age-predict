from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI()

class NameData(BaseModel):
    name: str

class Output(BaseModel):
    name: str
    age: int | None
    count: int | None
    source: str

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/predict-age")
async def predict_age(data: NameData):
    
    
    try:
        async with httpx.AsyncClient() as client:
            r = await client.get("https://api.agify.io", params={"name": data.name})
    except:
        raise HTTPException(status_code=500, detail="error while fetching data")
    
    if r.status_code != 200:
        raise HTTPException(status_code=500, detail="bad status code")
    
    d = r.json()
    return {
        "name": d.get("name", data.name),
        "age": d.get("age"),
        "count": d.get("count"),
        "source": "agify.io"
    }

@app.post("/get-age-simple")
async def get_age_simple(data: NameData):
    
    
    try:
        async with httpx.AsyncClient() as client:
            r = await client.get("https://api.agify.io", params={"name": data.name})
    except:
        raise HTTPException(status_code=500, detail="error from api")
    
    if r.status_code != 200:
        raise HTTPException(status_code=500, detail="api not ok")
    
    d = r.json()
    return {
        "name": d.get("name", data.name),
        "age": d.get("age"),
        "count": d.get("count"),
        "source": "agify.io"
    }
# uvicorn Task:app --reload

