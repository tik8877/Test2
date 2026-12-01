"""Small FastAPI application used by the CI testing exercise."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI(title="Testing API")
INDEX_FILE = Path(__file__).parent / "public" / "index.html"


@app.get("/")
def root() -> FileResponse:
    """Serve the simple landing page."""
    return FileResponse(INDEX_FILE)


@app.get("/hello", status_code=201)
def hello() -> dict[str, str]:
    return {"message": "Hello world!"}


@app.get("/about")
def about() -> dict[str, str]:
    return {"message": "О сайте"}


@app.get("/users/{id}")
def get_user_by_id(id: str) -> dict[str, str]:
    return {"user_id": id}


@app.get("/users")
def get_user(name: str, age: str) -> dict[str, str]:
    return {"user_name": name, "user_age": age}


@app.get("/notfound", status_code=404)
def notfound() -> dict[str, str]:
    return {"message": "Resource Not Found"}
