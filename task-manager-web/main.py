from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()
file = 'tasks.json'

class Task(BaseModel):
	id: int
	name: str
	finished: bool = False

def load_tasks() -> list:
	try:
		with open(file, 'r') as f:
			return json.load(f)
	except FileNotFoundError:
		return []

def save_tasks(tasks):
	with open(file, 'w') as f:
		json.dump(tasks, f, indent=4)

@app.get('/tasks')
def get_all_tasks():
	tasks = load_tasks()
	return tasks

@app.post('/tasks')
def add_task(new_task: Task):
	tasks = load_tasks()
	tasks.append(new_task.model_dump())
	save_tasks(tasks)

	return {"status": "succes", "message": "Task added succesfully!"}
