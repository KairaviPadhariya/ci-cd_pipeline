from fastapi import FastAPI

app = FastAPI(title="Mini DevOps Lab")


@app.get("/")
def home():
    return {"message": "Welcome to Mini DevOps Lab"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/info")
def info():
    return {
        "application": "Mini DevOps Lab",
        "version": "1.0.0"
    }