from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.workspace import Workspace
from typing import List, Optional
from uuid import UUID

class WorkspaceRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_workspace(self, workspace: Workspace) -> Workspace:
        self.session.add(workspace)
        await self.session.flush()
        return workspace

    async def get_workspace(self, workspace_id: UUID) -> Optional[Workspace]:
        result = await self.session.execute(select(Workspace).filter(Workspace.id == workspace_id))
        return result.scalars().first()

    async def list_workspaces(self, owner_id: UUID) -> List[Workspace]:
        result = await self.session.execute(
            select(Workspace).filter(Workspace.owner_id == owner_id)
        )
        return list(result.scalars().all())

    async def rename_workspace(self, workspace_id: UUID, new_name: str) -> Optional[Workspace]:
        workspace = await self.get_workspace(workspace_id)
        if workspace:
            workspace.name = new_name
            await self.session.flush()
        return workspace

    async def delete_workspace(self, workspace: Workspace):
        await self.session.delete(workspace)
        await self.session.flush()
