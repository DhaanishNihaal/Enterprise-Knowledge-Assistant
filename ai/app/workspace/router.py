from fastapi import APIRouter, Depends, status
from typing import List
from app.workspace.schemas import WorkspaceCreate, WorkspaceUpdate, WorkspaceResponse
from app.workspace.service import create_workspace, list_workspaces, update_workspace, delete_workspace
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/workspace", tags=["workspace"])

@router.post("", response_model=WorkspaceResponse, status_code=status.HTTP_201_CREATED)
async def create(request: WorkspaceCreate, current_user: User = Depends(get_current_user)):
    return await create_workspace(request, str(current_user.id))

@router.get("", response_model=List[WorkspaceResponse])
async def list_all(current_user: User = Depends(get_current_user)):
    return await list_workspaces(str(current_user.id))

@router.put("/{workspace_id}", response_model=WorkspaceResponse)
async def update(workspace_id: str, request: WorkspaceUpdate, current_user: User = Depends(get_current_user)):
    return await update_workspace(workspace_id, request, str(current_user.id))

@router.delete("/{workspace_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(workspace_id: str, current_user: User = Depends(get_current_user)):
    await delete_workspace(workspace_id, str(current_user.id))
