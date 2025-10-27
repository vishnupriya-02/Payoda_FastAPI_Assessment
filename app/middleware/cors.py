# app/middleware/cors.py
from starlette.middleware.cors import CORSMiddleware
from fastapi import FastAPI

def add_cors(app: FastAPI):
    """
    Add CORS middleware to the app.
    Allows all origins for simplicity.
    """
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )