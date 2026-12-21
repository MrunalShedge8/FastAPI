from fastapi import FastAPI
import mysql.connector

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/health")

def health_check():
    def health_check():
        return {
            "status": "healthy",
            "message": "API is running successfully"
        }