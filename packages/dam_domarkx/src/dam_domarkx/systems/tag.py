from collections.abc import Sequence

from dam.core.systems import system
from dam.core.transaction import WorldTransaction
from dam.models.core.entity import Entity
from sqlalchemy.future import select

from dam_domarkx.commands import CreateTag, GetTags
from dam_domarkx.models.git import Tag


@system(on_command=CreateTag)
async def create_tag(cmd: CreateTag, transaction: WorldTransaction) -> Entity:
    """Create a new tag."""
    session = transaction.session
    new_tag_entity = await transaction.create_entity()
    new_tag = Tag(
        workspace_id=cmd.workspace_id,
        name=cmd.name,
        commit_id=cmd.commit_id,
    )
    new_tag.entity = new_tag_entity
    session.add(new_tag)
    await session.commit()
    return new_tag_entity


@system(on_command=GetTags)
async def get_tags(cmd: GetTags, transaction: WorldTransaction) -> Sequence[Tag]:
    """Get all tags for a workspace."""
    session = transaction.session
    result = await session.execute(select(Tag).where(Tag.workspace_id == cmd.workspace_id))
    return result.scalars().all()
