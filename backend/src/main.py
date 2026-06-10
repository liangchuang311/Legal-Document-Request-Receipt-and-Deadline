from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.routes import (
    doc_router, deadline_router, material_router,
    bg_router, opinion_router, supplement_router,
    transfer_router, archive_router, calc_router, audit_router
)
from src.config.settings import settings

app = FastAPI(
    title=settings.app_name,
    description="法务文档请求收件与截止日期业务链路看板 API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(doc_router)
app.include_router(deadline_router)
app.include_router(material_router)
app.include_router(bg_router)
app.include_router(opinion_router)
app.include_router(supplement_router)
app.include_router(transfer_router)
app.include_router(archive_router)
app.include_router(calc_router)
app.include_router(audit_router)


@app.get("/")
def root():
    return {"message": "法务文档请求收件与截止日期业务链路看板 API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
