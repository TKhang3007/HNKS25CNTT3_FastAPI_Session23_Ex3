from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.auth_router import router as auth_router
from routers.user_router import router as user_router
from routers.resource_router import router as resource_router
from middleware.request_middleware import request_middleware

app = FastAPI(title="Learning Resource API", version="1.0.0")

app.middleware("http")(request_middleware)

origins = [
    "http://localhost:3000",
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=[
        "GET",
        "POST",
        "PATCH",
        "DELETE",
        "OPTIONS"
    ],
    allow_headers=[
        "Authorization",
        "Content-Type"
    ]
)

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(resource_router)

@app.get("/health")
def health():
    return {
        "status": "ok",
        "message": "API đang hoạt động"
    }