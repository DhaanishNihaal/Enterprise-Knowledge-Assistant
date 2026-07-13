from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import uuid

from app.database.session import get_db
from app.workspace.schemas import WorkspaceCreate, WorkspaceUpdate, WorkspaceResponse
from app.workspace.service import create_workspace, list_workspaces, update_workspace, delete_workspace
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/workspace", tags=["workspace"])

@router.post("", response_model=WorkspaceResponse, status_code=status.HTTP_201_CREATED)
async def create(
    request: WorkspaceCreate,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db)
):
    return await create_workspace(request, current_user.id, session)

@router.get("", response_model=List[WorkspaceResponse])
async def list_all(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db)
):
    return await list_workspaces(current_user.id, session)

@router.put("/{workspace_id}", response_model=WorkspaceResponse)
async def update(
    workspace_id: uuid.UUID,
    request: WorkspaceUpdate,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db)
):
    return await update_workspace(workspace_id, request, current_user.id, session)

@router.delete("/{workspace_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(
    workspace_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db)
):
    await delete_workspace(workspace_id, current_user.id, session)
