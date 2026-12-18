from fastapi import FastAPI, Response, status

from lensai_backend.db import check_database

app = FastAPI(title="LensAI API")


@app.get("/health")
def health(response: Response) -> dict[str, str]:
    if check_database():
        return {"status": "ok", "database": "ok"}

    response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {"status": "degraded", "database": "unavailable"}
