from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI()

class GithubUser(BaseModel):
	login: str
	name: str | None = None
	followers: int
	public_repos: int
	avatar_url: str

@app.get('/github/{username}', response_model=GithubUser)
def get_github_profile(username: str):
	url = f"https://api.github.com/users/{username}"

	response = httpx.get(url)

	if response.status_code == 404:
		raise HTTPException(status_code=404, detail="User not found")

	return response.json()

class GithubRepos(BaseModel):
	name: str
	html_url: str
	stargazers_count: int

@app.get('/github/{username}/repos', response_model = list[GithubRepos])
def get_github_repos(username: str):
	url = f"https://api.github.com/users/{username}/repos"

	response = httpx.get(url)

	if response.status_code == 404:
		raise HTTPException(status_code=404, detail="User not found")

	return response.json()