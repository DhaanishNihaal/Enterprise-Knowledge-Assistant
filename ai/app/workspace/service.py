from app.database.mongodb import get_database
from app.models.workspace import Workspace
from app.workspace.schemas import WorkspaceCreate, WorkspaceUpdate, WorkspaceResponse
from fastapi import HTTPException, status
from bson import ObjectId
from typing import List
from datetime import datetime, timezone

async def create_workspace(request: WorkspaceCreate, owner_id: str) -> WorkspaceResponse:
    db = get_database()
    workspaces_collection = db["workspaces"]

    new_workspace = Workspace(owner_id=owner_id, name=request.name)
    workspace_data = new_workspace.model_dump(by_alias=True, exclude={"id"})
    
    result = await workspaces_collection.insert_one(workspace_data)
    created_workspace = await workspaces_collection.find_one({"_id": result.inserted_id})
    
    return WorkspaceResponse(
        id=str(created_workspace["_id"]),
        owner_id=created_workspace["owner_id"],
        name=created_workspace["name"],
        created_at=created_workspace["created_at"],
        updated_at=created_workspace["updated_at"]
    )

async def list_workspaces(owner_id: str) -> List[WorkspaceResponse]:
    db = get_database()
    workspaces_collection = db["workspaces"]
    
    workspaces = []
    cursor = workspaces_collection.find({"owner_id": owner_id})
    async for document in cursor:
        workspaces.append(WorkspaceResponse(
            id=str(document["_id"]),
            owner_id=document["owner_id"],
            name=document["name"],
            created_at=document["created_at"],
            updated_at=document["updated_at"]
        ))
    return workspaces

async def update_workspace(workspace_id: str, request: WorkspaceUpdate, owner_id: str) -> WorkspaceResponse:
    db = get_database()
    workspaces_collection = db["workspaces"]
    
    try:
        obj_id = ObjectId(workspace_id)
    except Exception:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid workspace ID format")

    existing = await workspaces_collection.find_one({"_id": obj_id})
    if not existing:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found")
        
    if existing["owner_id"] != owner_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this workspace")

    update_data = {
        "name": request.name,
        "updated_at": datetime.now(timezone.utc)
    }

    await workspaces_collection.update_one({"_id": obj_id}, {"$set": update_data})
    updated_workspace = await workspaces_collection.find_one({"_id": obj_id})

    return WorkspaceResponse(
        id=str(updated_workspace["_id"]),
        owner_id=updated_workspace["owner_id"],
        name=updated_workspace["name"],
        created_at=updated_workspace["created_at"],
        updated_at=updated_workspace["updated_at"]
    )

async def delete_workspace(workspace_id: str, owner_id: str):
    db = get_database()
    workspaces_collection = db["workspaces"]
    
    try:
        obj_id = ObjectId(workspace_id)
    except Exception:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid workspace ID format")

    existing = await workspaces_collection.find_one({"_id": obj_id})
    if not existing:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found")
        
    if existing["owner_id"] != owner_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete this workspace")

    await workspaces_collection.delete_one({"_id": obj_id})
