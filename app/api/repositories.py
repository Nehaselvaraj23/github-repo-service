from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import httpx
from uuid import UUID

from app.core.database import get_db
from app.schemas.repository import RepositoryCreate, RepositoryUpdate, RepositoryResponse
from app.models.repository import Repository
from app.crud.repository import (
    create_repository,
    get_repository_by_id,
    get_all_repositories,
    update_repository,
    delete_repository,
)

router = APIRouter(prefix="/repositories", tags=["Repositories"])

@router.post("/", response_model=RepositoryResponse, status_code=201)
async def create_repo(payload: RepositoryCreate, db: AsyncSession = Depends(get_db)):
    url = f"https://api.github.com/repos/{payload.owner}/{payload.repo}"

    async with httpx.AsyncClient() as client:
        res = await client.get(url)

    if res.status_code != 200:
        raise HTTPException(status_code=404, detail="GitHub repo not found")

    data = res.json()
    repo = Repository(
        name=data["name"],
        owner=data["owner"]["login"],
        stars=data["stargazers_count"],
        forks=data["forks_count"],
        language=data["language"],
        url=data["html_url"],
    )

    saved = await create_repository(db, repo)
    if not saved:
        raise HTTPException(status_code=409, detail="Repository already exists")
    return saved

@router.get("/", response_model=list[RepositoryResponse])
async def get_all(db: AsyncSession = Depends(get_db)):
    return await get_all_repositories(db)

@router.get("/{repo_id}", response_model=RepositoryResponse)
async def get_one(repo_id: UUID, db: AsyncSession = Depends(get_db)):
    repo = await get_repository_by_id(db, str(repo_id))
    if not repo:
        raise HTTPException(status_code=404, detail="Not found")
    return repo

@router.put("/{repo_id}", response_model=RepositoryResponse)
async def update(repo_id: UUID, payload: RepositoryUpdate, db: AsyncSession = Depends(get_db)):
    repo = await get_repository_by_id(db, str(repo_id))
    if not repo:
        raise HTTPException(status_code=404, detail="Not found")
    return await update_repository(db, repo, payload.stars, payload.forks)

@router.delete("/{repo_id}", status_code=204)
async def delete(repo_id: UUID, db: AsyncSession = Depends(get_db)):
    repo = await get_repository_by_id(db, str(repo_id))
    if not repo:
        raise HTTPException(status_code=404, detail="Not found")
    await delete_repository(db, repo)
