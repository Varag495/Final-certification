from employee import Employee
from task import Task
from project import Project
from valid import check_emails
from storage import save_tasks,save_employee,save_projects, load_employee
import tkinter as tk
from gui import ProjectPlannerApp

def main():
    # === Точка входа для запуска GUI ===
    root = tk.Tk()
    app = ProjectPlannerApp(root)
    root.mainloop()
  
if __name__ == "__main__":
    main()
