from pydantic import BaseModel

class RepositoryCreate(BaseModel):
    owner: str
    repo: str

class RepositoryUpdate(BaseModel):
    stars: int
    forks: int

class RepositoryResponse(BaseModel):
    id: str
    name: str
    owner: str
    stars: int
    forks: int
    language: str | None
    url: str

    class Config:
        orm_mode = True
