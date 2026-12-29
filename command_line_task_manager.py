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
def save_task(tasks):
    with open(File_name,"w") as file:
        for task_id, task in tasks.items():
            file.write(f"{task_id} | {task['title']} | {task['status']}\n")

def add_task(tasks):
    title = input("Enter task title:")
    task_id = max(tasks.keys(),default = 0) + 1
    tasks[task_id] = {"title" : title,"status":"incomplete"}
    print(f"Task'{title}' added.")

def view_task(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        for task_id, task in tasks.items():
            print(f"{task_id} {task['title']} - {task['status']}")

def mark_task_complete(tasks):
    task_id = int(input("Enter task ID to mark as complete:"))
    if task_id in tasks:
        tasks[task_id]["status"] = "Complete"
        print(f"Task '{tasks[task_id]['title']}'marked as complete.")
    else:
        print("Task ID is not found.")

def delete_task(tasks):
    task_id = int(input("Enter task ID to mark to delete:"))
    if task_id in tasks:
        deleted_task = tasks.pop(task_id)
        print(f"Task '{tasks[task_id]['title']}'deleted")
    else:
        print("Task ID is not found.")
def main():
    task = load_tasks()
    while True:
        print("\nTask Manager Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Tasks as complete")
        print("4. Delete task")
        print("5. Exit") 
        choice = input("Enter your choice:")

        if choice == "1":
            add_task(task)
        elif choice == "2":
            view_task(task)
        elif choice == "3":
            mark_task_complete(task)
        elif choice == "4":
            delete_task(task)
        elif choice == "5":
            save_task(task)
            print("GoodBye")
            break    
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()


