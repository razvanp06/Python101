from fastapi import FastAPI, HTTPException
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

	return {"status": "success", "message": "Task added successfully!"}

@app.put('/tasks/{task_id}')
def finish_task(task_id: int):
	tasks = load_tasks()
	for task in tasks:
		if task["id"] == task_id:
			task["finished"] = True
			save_tasks(tasks)
			return {"status": "success", "message": f"Task {task_id} changed successfully!"}
	raise HTTPException(status_code=404, detail="Task not found")

@app.delete('/tasks/{task_id}')
def delete_task(task_id: int):
	tasks = load_tasks()
	delete = None

	for task in tasks:
		if task["id"] == task_id:
			delete = task
	
	if delete is None:
		raise HTTPException(status_code=404, detail="Task not found")
	else:
		tasks.remove(delete)
		save_tasks(tasks)
		return {"status": "success", "message": "Task removed successfully"}