from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Maya Starter")


class WhoAmI(BaseModel):
    app: str
    version: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/whoami", response_model=WhoAmI)
def whoami() -> dict[str, str]:
    return WhoAmI(app="Maya Starter", version="0.0.1")


@app.get("/hello/{name}")
def hello(name: str, shout: bool = False) -> dict[str, str]:
    msg = f"hello, {name}"

    if shout:
        msg = msg.upper()

    return {"message": msg}
