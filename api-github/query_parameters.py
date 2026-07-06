from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()

class GithubRepos(BaseModel):
	name: str
	html_url: str
	stargazers_count: int

@app.get('/github/{username}', response_model=list[GithubRepos])
def get_repos(username: str, min_stars: int = 0):
	url = f"https://api.github.com/users/{username}/repos"

	response = httpx.get(url)

	if response.status_code == 404:
		raise HTTPException(status_code=404, detail="Sorry bro")

	projects = response.json()
	repos = []

	for repo in projects:
		stars = repo.get("stargazers_count", 0)
	
		if stars >= min_stars:
			repos.append(repo)

	return repos