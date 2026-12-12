import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from api.routes import router

app = FastAPI(title="CacheX API")
origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(CORSMiddleware, allow_origins=origins,
                   allow_methods=["*"], allow_headers=["*"])
app.include_router(router)

@app.exception_handler(NotImplementedError)
def not_ready(request, exc):
    # Shows which teammate's function is still empty
    return JSONResponse(status_code=501, content={"detail": str(exc)})