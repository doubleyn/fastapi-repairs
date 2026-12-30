from fastapi import FastAPI
from routers.repairs import router as repairs_router

app = FastAPI()

@app.get("/")
def root():
    return {"message": "수리점 API예요"}

app.include_router(router=repairs_router)