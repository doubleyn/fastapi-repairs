from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "수리점 API예요"}