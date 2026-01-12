import os
import csv
import pandas as pd

from employee import Employee
from task import Task
from project import Project


# Путь к файлу данных
DATA_DIR = "data"
CSV_tasks = os.path.join(DATA_DIR, "tasks.csv")
CSV_Employees = os.path.join(DATA_DIR, "employees.csv")
CSV_projects = os.path.join(DATA_DIR, "projects.csv")
CSV_load = os.path.join(DATA_DIR, "add_employee.csv")

def ensure_data_dir():     #Создаёт папку 'data', если она не существует
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def save_tasks(tasks): #сохраняем task
    ensure_data_dir()
    file_exists = os.path.isfile(CSV_tasks)
    try:
        with open(CSV_tasks, mode='a', newline='', encoding='utf-8') as f:
            fieldnames = ["title", "description", "status", "assigned_employee"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists: # Записываем заголовок только при создании файла
                writer.writeheader()
            writer.writerow(tasks.to_dict())  # Записываем task
    except Exception as e:
        print(f"Ошибка при сохранении данных: {e}")

def save_employee(employee): #сохраняем employee
    ensure_data_dir()
    file_exists = os.path.isfile(CSV_Employees)
    try:
        with open(CSV_Employees, mode='a', newline='', encoding='utf-8') as f:
            fieldnames = ["name", "position", "salary", "hours_worked","emails"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:  # Записываем заголовок только при создании файла
                writer.writeheader()
            writer.writerow(employee.to_dict()) # Записываем employee
    except Exception as e:
        print(f"Ошибка при сохранении данных: {e}")

def save_projects(projects): #сохраняем projects
    if not projects:
        return  # нечего сохранять

    ensure_data_dir()
    file_exists = os.path.isfile(CSV_projects)
    try:
        with open(CSV_projects, mode='a', newline='', encoding='utf-8') as f:
            fieldnames = ["title", "goal","start_date", "end_date", "tasks"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:  # Записываем заголовок только при создании файла
                writer.writeheader()
            writer.writerow(projects.to_dict())

    except Exception as e:
        print(f"Ошибка при сохранении данных: {e}")

def upd_projects(row_id, project):
    ensure_data_dir()
    
    try:
        # Читаем весь файл
        with open(CSV_projects, mode='r', newline='', encoding='utf-8') as fr:
            reader = csv.DictReader(fr)
            rows = list(reader)
        
        if row_id < 0 or row_id >= len(rows):
            raise ValueError(f"Неверный ID строки: {row_id}")
        
        # Обновляем только выбранную строку
        rows[row_id] = project.to_dict()
        
        # Записываем обратно
        with open(CSV_projects, mode='w', newline='', encoding='utf-8') as fw:
            fieldnames = ["title", "goal", "start_date", "end_date", "tasks"]
            writer = csv.DictWriter(fw, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
            
    except Exception as e:
        print(f"Ошибка при обновлении данных: {e}")

def upd_task(row_id,task): #обновляем projects
    if not task:
        return  # нечего сохранять

    ensure_data_dir()

    try:
        with open(CSV_tasks, mode='r', newline='', encoding='utf-8') as fr:
            reader = csv.reader(fr)
            rows = list(reader)
            rows.remove(rows[row_id+1])
            dict = str(task).split(',')
            rows.insert(row_id+1, dict)
        with open(CSV_tasks, mode='w', newline='', encoding='utf-8') as fw:
            writer_all =csv.writer(fw)
            writer_all.writerows(rows)
            # writer = csv.DictWriter(fw, fieldnames=fieldnames)
            # writer.writerow(task.to_dict())

    except Exception as e:
        print(f"Ошибка при обновлении данных задачи: {e}")

def load_projects():
    projects = []
    ensure_data_dir()

    if not os.path.exists(CSV_projects):
        return projects

    try:
        with open(CSV_projects, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                p = Project(
                    title=row["title"],
                    goal=row["goal"],
                    start_date=row["start_date"],
                    end_date=row["end_date"]
                )
                
                # Загружаем задачи из строки
                if row.get("tasks"):
                    # Разделяем строку по запятым
                    task_titles = [t.strip() for t in row["tasks"].split(",") if t.strip()]
                    # Можно загрузить полные объекты Task, или хранить как строки
                    for task_title in task_titles:
                        p.add_task(task_title)  # или load_task_by_title(task_title)
                
                projects.append(p)

    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
        return []

    return projects

def load_tasks():
    """
    Загружает все задачи из CSV-файла и возвращает список объектов Task.
    """
    tasks = []
    ensure_data_dir()

    if not os.path.exists(CSV_tasks):
        return tasks  # первый запуск — файла ещё нет

    try:
        with open(CSV_tasks, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Преобразуем строку CSV в объект Task
                t = Task(
                    title=row["title"],
                    description=row["description"],
                    status=row["status"],
                    assigned_employee=row["assigned_employee"]
                )
                tasks.append(t)

    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
        return []  # возвращаем пустой список при ошибке

    return tasks

def load_employee_df(): #загружаем employee из файла. Нет сценария дальнейшего использованния данных из файла.
    ensure_data_dir()
    file_exists = os.path.isfile(CSV_Employees)
    df_without_nan = pd.DataFrame()
    try:
        with open(CSV_Employees, mode='a', newline='', encoding='utf-8') as f:
            fieldnames = ["name", "position", "salary", "hours_worked","emails"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:  # Записываем заголовок только при создании файла
                writer.writeheader()
        df = pd.read_csv(f"{DATA_DIR}/employees.csv") #читаем файл
        df_without_nan = df.dropna() #исключаем строки с пропущенными значениями
    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
    return df_without_nan

def load_employee():
    """
    Загружает всех сотрудников из CSV-файла и возвращает список объектов Employee.
    """
    emp = []
    ensure_data_dir()

    if not os.path.exists(CSV_Employees):
        return emp  # первый запуск — файла ещё нет

    try:
        with open(CSV_Employees, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Преобразуем строку CSV в объект Employee
                e = Employee(
                    name=row["name"],
                    position=row["position"],
                    salary=row["salary"],
                    hours_worked=row["hours_worked"],
                    emails=row['emails']
                )
                emp.append(e)

    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
        return []  # возвращаем пустой список при ошибке

    return emp

def load_task_df(): #загружаем employee из файла. Нет сценария дальнейшего использованния данных из файла.
    ensure_data_dir()
    try:
        df = pd.read_csv(f"{DATA_DIR}/tasks.csv") #читаем файл
    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
    return df