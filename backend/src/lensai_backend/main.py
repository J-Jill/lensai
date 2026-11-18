from fastapi import FastAPI

app = FastAPI(title="LensAI API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
