import json

file = "tasks.json"

def load_tasks() -> list:
	try:
		with open(file, "r") as f:
			return json.load(f)
	except FileNotFoundError:
		return []

def save_tasks(tasks) -> list:
	with open(file, "w") as f:
		json.dump(tasks, f, indent=4)
	return load_tasks()

def main():
	tasks = load_tasks()
	print("Succesfully loaded data!!")

	print("Menu options:")
	print("[1] - See tasks")
	print("[2] - Add tasks")
	print("[3] - Solve tasks")
	print("[4] - Exit menu")

	while True:
		option = input()

		if option == '1':
			for task in tasks:
				print(f"Task: {task["name"]} -> Finished: ", "No" if not task["finished"] else "Yes")
		elif option == '2':
			task_name = input("Insert a new task name:\n")
			id = 1 if len(tasks) == 0 else tasks[-1]["id"] + 1
			new_task = {"id": id, "name": task_name, "finished": False}
			tasks.append(new_task)
			tasks = save_tasks(tasks)
		elif option == '3':
			solve = input("Select the task you finished:\n")
			for task in tasks:
				if task["id"] == int(solve):
					task["finished"] = True
					tasks = save_tasks(tasks)
					break
		elif option == '4':
			break
		else:
			print("Try another valid number from the menu options")

if __name__ == "__main__":
	main()