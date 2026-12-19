from fastapi import FastAPI

app = FastAPI(title="Unile API")


@app.get("/health")
def health():
    return {"status": "ok"}