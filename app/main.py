from fastapi import FastAPI

app = FastAPI(
    title="Employee Management System",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Employee Management API is running"
    }