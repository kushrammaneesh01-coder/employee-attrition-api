import os
import time

from dotenv import load_dotenv

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from routers import (
    auth,
    employees,
    attrition
)


load_dotenv()


APP_NAME = os.getenv(
    "APP_NAME",
    "Employee Attrition Prediction API"
)


app = FastAPI(
    title=APP_NAME
)

@app.get("/")
def root():
    return {"message": "Employee Attrition API is running"}


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.middleware("http")
async def measure_time(
    request: Request,
    call_next
):

    start = time.time()

    response = await call_next(request)

    duration = time.time() - start

    print(
        f"{request.method} {request.url} "
        f"took {duration:.4f}s"
    )

    return response


Base.metadata.create_all(
    bind=engine
)


app.include_router(
    employees.router
)

app.include_router(
    attrition.router
)

app.include_router(
    auth.router
)