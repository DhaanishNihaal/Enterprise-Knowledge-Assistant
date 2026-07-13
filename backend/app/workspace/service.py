from app.models.workspace import Workspace
from app.workspace.schemas import WorkspaceCreate, WorkspaceUpdate, WorkspaceResponse
from app.repositories.workspace_repository import WorkspaceRepository
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import uuid

async def create_workspace(request: WorkspaceCreate, owner_id: uuid.UUID, session: AsyncSession) -> WorkspaceResponse:
    repo = WorkspaceRepository(session)
    new_workspace = Workspace(owner_id=owner_id, name=request.name)
    created = await repo.create_workspace(new_workspace)
    await session.commit()
    return WorkspaceResponse.model_validate(created)

async def list_workspaces(owner_id: uuid.UUID, session: AsyncSession) -> List[WorkspaceResponse]:
    repo = WorkspaceRepository(session)
    workspaces = await repo.list_workspaces(owner_id)
    return [WorkspaceResponse.model_validate(w) for w in workspaces]

async def update_workspace(workspace_id: uuid.UUID, request: WorkspaceUpdate, owner_id: uuid.UUID, session: AsyncSession) -> WorkspaceResponse:
    repo = WorkspaceRepository(session)
    workspace = await repo.get_workspace(workspace_id)
    
    if not workspace:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found")
        
    if workspace.owner_id != owner_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this workspace")

    # In a real app we might have a unique constraint on (owner_id, name)
    # The DB will throw an IntegrityError if it already exists, or we could check first.
    # To be safe, we just let it proceed. If needed, you'd add a check here.

    updated = await repo.rename_workspace(workspace_id, request.name)
    await session.commit()
    return WorkspaceResponse.model_validate(updated)

async def delete_workspace(workspace_id: uuid.UUID, owner_id: uuid.UUID, session: AsyncSession):
    repo = WorkspaceRepository(session)
    workspace = await repo.get_workspace(workspace_id)
    
    if not workspace:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found")
        
    if workspace.owner_id != owner_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete this workspace")

    await repo.delete_workspace(workspace)
    await session.commit()
