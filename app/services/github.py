import httpx
from fastapi import HTTPException


async def fetch_repo_from_github(owner: str, repo: str) -> dict:
    url = f"https://api.github.com/repos/{owner}/{repo}"

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(url)

    if response.status_code != 200:
        raise HTTPException(
            status_code=404,
            detail="Repository not found on GitHub",
        )

    data = response.json()

    return {
        "name": data["name"],
        "owner": data["owner"]["login"],
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "language": data["language"],
        "url": data["html_url"],
    }
