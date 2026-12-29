from fastapi import FastAPI

app = FastAPI(title="Mini DevOps Lab")


@app.get("/")
def home():
    return {"message": "My first CI/CD project"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/info")
def info():
    return {
        "application": "Mini DevOps Lab",
        "version": "2.0.0",
        "environment": "development"
    }