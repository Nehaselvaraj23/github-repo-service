from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.repository import Repository

async def create_repository(db: AsyncSession, repo: Repository):
    # check duplicate
    existing = await get_repository_by_url(db, repo.url)
    if existing:
        return None
    db.add(repo)
    await db.commit()
    await db.refresh(repo)
    return repo

async def get_repository_by_id(db: AsyncSession, repo_id: str):
    result = await db.execute(select(Repository).where(Repository.id == repo_id))
    return result.scalars().first()

async def get_repository_by_url(db: AsyncSession, url: str):
    result = await db.execute(select(Repository).where(Repository.url == url))
    return result.scalars().first()

async def get_all_repositories(db: AsyncSession):
    result = await db.execute(select(Repository))
    return result.scalars().all()

async def update_repository(db: AsyncSession, repo: Repository, stars: int, forks: int):
    repo.stars = stars
    repo.forks = forks
    db.add(repo)
    await db.commit()
    await db.refresh(repo)
    return repo

async def delete_repository(db: AsyncSession, repo: Repository):
    await db.delete(repo)
    await db.commit()
