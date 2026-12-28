import os 

# File to store tasks

File_name = "task.txt"

def load_tasks():
    tasks = {}
    if os.path.exists(File_name):
        with open(File_name,"r")as file:
            for line in file:
                task_id , title , status = line.strip(" | ")
                tasks[int(task_id)] = {"title":title,"status" :status}
    return tasks

# Save tasks to file 
def save_task(task):
    with open("File_name","w") as file:
        for task_id, task in task.items():
            file.write(f"{task_id} | {task['title']} | {task['status']}\n")

def add_task(tasks):
    title = input("Enter task title:")
    task_id = max(tasks.keys(),default = 0) + 1
    tasks[task_id] = {"title" : title,"status":"incomplete"}
    print(f"Task'{title}' added.")