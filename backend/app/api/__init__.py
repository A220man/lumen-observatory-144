from fastapi import APIRouter
from app.api.agents import router as agents_router
from app.api.executions import router as executions_router
from app.api.workspaces import router as workspaces_router

api_router = APIRouter()

api_router.include_router(agents_router)
api_router.include_router(executions_router)
api_router.include_router(workspaces_router)


@api_router.get("/health")
async def health_check():
    return {"status": "ok", "service": "lumen-observatory-api"}


@api_router.get("/")
async def root():
    return {"message": "Lumen Observatory API", "version": "0.1.0"}
