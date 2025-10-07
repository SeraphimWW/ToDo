import datetime
from termcolor import colored

TASK_FILE = "tasks.txt"

def load_tasks(filename):
    tasks = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            date_str, task_text = line.split("|", 1)
            task_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            tasks.append((task_date, task_text))
    return tasks

def show_tasks(tasks):
    today = datetime.date.today()
    for task_date, task_text in tasks:
        if task_date < today:
            print(colored(f"{task_date} | {task_text}", "red"))  
        elif task_date == today:
            print(colored(f"{task_date} | {task_text}", "yellow"))  
        else:
            print(colored(f"{task_date} | {task_text}", "green"))  

def add_task(filename, date_str, task_text):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{date_str}|{task_text}\n")

if __name__ == "__main__":
    while True:
        print("\n1. Показать все задачи")
        print("2. Добавить задачу")
        print("3. Выйти")
        choice = input("Выберите действие: ")
        
        if choice == "1":
            tasks = load_tasks(TASK_FILE)
            show_tasks(tasks)
        elif choice == "2":
            date_str = input("Введите дату задачи (YYYY-MM-DD): ")
            task_text = input("Введите текст задачи: ")
            add_task(TASK_FILE, date_str, task_text)
            print("Задача добавлена!")
        elif choice == "3":
            break
        else:
            print("Неверный выбор. Попробуйте снова.")
