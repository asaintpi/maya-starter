from fastapi import FastAPI

app = FastAPI(title="Maya Starter")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/whoami")
def whoami() -> dict[str, str]:
    return {"app": "Maya Starter", "version": "0.0.1"}
