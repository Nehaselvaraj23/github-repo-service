import httpx

async def fetch_github_repo(owner: str, repo: str):
    url = f"https://api.github.com/repos/{owner}/{repo}"
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(url)
            if resp.status_code == 404:
                return None
            resp.raise_for_status()
            data = resp.json()
            return {
                "name": data["name"],
                "owner": data["owner"]["login"],
                "stars": data["stargazers_count"],
                "forks": data["forks_count"],
                "language": data["language"],
                "url": data["html_url"]
            }
    except httpx.RequestError:
        return None
