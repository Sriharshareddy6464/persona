from fastapi import FastAPI

from src.api.upload import router as upload_router
from src.api.jd import router as jd_router
from src.api.query import router as query_router

app = FastAPI()


app.include_router(upload_router)

app.include_router(jd_router)

app.include_router(query_router)


@app.get("/")
def root():

    return {

        "app":"Persona",

        "version":"v2-dev"

    }