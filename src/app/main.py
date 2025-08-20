from fastapi import FastAPI

app = FastAPI(title="Maya Starter")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/whoami")
def whoami() -> dict[str, str]:
    return {"app": "Maya Starter", "version": "0.0.1"}


@app.get("/hello/{name}")
def hello(name: str, shout: bool = False) -> dict[str, str]:
    msg = f"hello, {name}"

    if shout:
        msg = msg.upper()

    return {"message": msg}
