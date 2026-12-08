from typing import Optional, List
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.workspace import Workspace
from app.schemas.workspace import (
    WorkspaceCreate,
    WorkspaceUpdate,
    WorkspaceResponse,
    WorkspaceListResponse,
)

router = APIRouter(prefix="/workspaces", tags=["workspaces"])


@router.post("", response_model=WorkspaceResponse, status_code=status.HTTP_201_CREATED)
async def create_workspace(
    payload: WorkspaceCreate,
    db: AsyncSession = Depends(get_db),
) -> Workspace:
    """Create a new workspace."""
    workspace = Workspace(
        name=payload.name,
        description=payload.description,
        config=payload.config or {},
    )
    db.add(workspace)
    await db.commit()
    await db.refresh(workspace)
    return workspace


@router.get("", response_model=WorkspaceListResponse)
async def list_workspaces(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=100),
    name: Optional[str] = Query(None, min_length=1, max_length=255),
    db: AsyncSession = Depends(get_db),
) -> WorkspaceListResponse:
    """List workspaces with pagination and optional name filtering."""
    query = select(Workspace)
    count_query = select(func.count()).select_from(Workspace)

    if name:
        query = query.filter(Workspace.name.ilike(f"%{name}%"))
        count_query = count_query.filter(Workspace.name.ilike(f"%{name}%"))

    total_stmt = await db.execute(count_query)
    total = total_stmt.scalar()

    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    items = result.scalars().all()

    return WorkspaceListResponse(
        items=[WorkspaceResponse.model_validate(item) for item in items],
        total=total or 0,
        page=page,
        page_size=page_size,
    )
