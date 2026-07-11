from fastapi import FastAPI

app = FastAPI(title="LangGraph Template")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
