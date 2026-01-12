import tkinter as tk
from tkinter import ttk, messagebox
from project import Project
from storage import save_projects, load_projects, load_tasks, load_employee, load_employee_df, save_tasks, save_employee,upd_projects,upd_task, load_task_df
from valid import validate_date, validate_title, check_emails
from employee import Employee
from task import Task
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class ProjectPlannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Проектный планировщик")
        self.root.geometry("800x600")
        self.root.minsize(700, 500)

        # Загружаем существующие операции
        self.projects = load_projects()
        self.tasks = load_tasks()
        self.employees = load_employee()


        self.notebook = ttk.Notebook()
        self.notebook.pack (expand=True, fill="both")

        # Создаём виджеты
       
        self.create_widgets(self.notebook)
        self.refresh_projects_table()
        self.create_tasks(self.notebook)
        self.refresh_task_table()
        self.create_employee(self.notebook)
        self.refresh_emp_table()
        self.create_reports(self.notebook) 

    def create_widgets(self, notebook):
        proj_frame = ttk.Frame(notebook)
        notebook.add(proj_frame, text="Проекты")

        # === Верхняя панель: форма ввода ===
        input_frame = ttk.LabelFrame(proj_frame, text=" ➕ Новый проект", padding=(10, 10))
        input_frame.pack(fill="x", padx=30, pady=(10, 5))
        

        # Наименование проекта
        ttk.Label(input_frame, text="Наименование проекта:").grid(row=0, column=0, sticky="w", pady=(10, 0))
        self.project_title_var = tk.StringVar()
        project_title_entry = ttk.Entry(input_frame, textvariable=self.project_title_var, width=40)
        project_title_entry.grid(row=0, column=1, sticky="w")

        # Цель проекта
        ttk.Label(input_frame, text="Цель проекта:").grid(row=1, column=0, sticky="w", pady=(10, 0))
        self.proj_goal_var = tk.StringVar()
        proj_goal_entry = ttk.Entry(input_frame, textvariable=self.proj_goal_var, width=40)
        proj_goal_entry.grid(row=1, column=1, sticky="w", pady=(10, 0))

        # Дата старта проекта
        ttk.Label(input_frame, text="Дата начала работ (ГГГГ-ММ-ДД):").grid(row=2, column=0, sticky="w", pady=(10, 0))
        self.start_proj_date_var = tk.StringVar(value="2026-01-10")
        start_proj_date_entry = ttk.Entry(input_frame, textvariable=self.start_proj_date_var, width=15)
        start_proj_date_entry.grid(row=2, column=1, sticky="w", pady=(10, 0))

        # Планируемая дата окончания проекта
        ttk.Label(input_frame, text="Планируемая дата окончания проекта (ГГГГ-ММ-ДД):").grid(row=3, column=0, sticky="w", pady=(10, 0))
        self.end_proj_date_var = tk.StringVar(value="2026-12-31")
        end_proj_date_entry = ttk.Entry(input_frame, textvariable=self.end_proj_date_var, width=15)
        end_proj_date_entry.grid(row=3, column=1, sticky="w", pady=(10, 0))

        # Кнопка "Добавить"
        add_btn = ttk.Button(input_frame, text=" Добавить проект", command=self.add_proj)
        add_btn.grid(row=4, column=0, columnspan=3, pady=(15, 0))

        # Кнопка "Обновить"
        add_btn = ttk.Button(input_frame, text="Обновить проект", command=self.upd_proj)
        add_btn.grid(row=4, column=1, columnspan=3, pady=(15, 0))

        # Кнопка "Прикрепить задачу"
        add_btn = ttk.Button(input_frame, text="Добавить задачу", command=self.click)
        add_btn.grid(row=4, column=2, columnspan=3, pady=(15, 0))

        # === Таблица проектов ===
        proj_frame = ttk.LabelFrame(proj_frame, text=" 📜 Сисок проектов ", padding=(10, 10))
        proj_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Создаём Treeview (таблицу)
        columns = ("proj_name", "proj_goal", "start_date", "end_date", "tasks")
        self.proj_tree = ttk.Treeview(proj_frame, columns=columns, show="tree headings", height=12) #show = "headings"
        self.proj_tree.bind("<<TreeviewSelect>>", self.item_selected)
        # Заголовки
        self.proj_tree.heading("proj_name", text="Имя проекта", command=lambda: self.sort_proj(0, False))
        self.proj_tree.heading("proj_goal", text="Цель проекта", command=lambda: self.sort_proj(1, False))
        self.proj_tree.heading("start_date", text="Дата начала", command=lambda: self.sort_proj(2, False))
        self.proj_tree.heading("end_date", text="Дата окончания", command=lambda: self.sort_proj(3, False))
        self.proj_tree.heading("tasks", text="Задачи", command=lambda: self.sort_proj(4, False))       


        # Ширина колонок
        self.proj_tree.column("proj_name", width=100, anchor="center")
        self.proj_tree.column("proj_goal", width=200)
        self.proj_tree.column("start_date", width=100, anchor="center")
        self.proj_tree.column("end_date", width=100, anchor="center")
        self.proj_tree.column("tasks", width=100, anchor="center")


        # Полоса прокрутки
        scrollbar = ttk.Scrollbar(proj_frame, orient="vertical", command=self.proj_tree.yview)
        self.proj_tree.configure(yscroll=scrollbar.set)

        # Размещение
        self.proj_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Уменьшение размера 0 колонки
        minwidth = self.proj_tree.column('#0', option='minwidth')
        self.proj_tree.column('#0', width=minwidth)

    def create_tasks(self, notebook):
        task_frame = ttk.Frame(notebook)
        notebook.add(task_frame, text="Задачи")

        # === Верхняя панель: форма ввода ===
        input_task_frame = ttk.LabelFrame(task_frame, text=" ➕ Новая задача", padding=(10, 10))
        input_task_frame.pack(fill="x", padx=30, pady=(10, 5))

        # Наименование задачи
        ttk.Label(input_task_frame, text="Наименование задачи:").grid(row=0, column=0, sticky="w", pady=(10, 0))
        self.task_title_var = tk.StringVar()
        task_title_entry = ttk.Entry(input_task_frame, textvariable=self.task_title_var, width=40)
        task_title_entry.grid(row=0, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # Описание задачи
        ttk.Label(input_task_frame, text="Описание задачи:").grid(row=1, column=0, sticky="w", pady=(10, 0))
        self.task_discription_var = tk.StringVar()
        task_discription_entry = ttk.Entry(input_task_frame, textvariable=self.task_discription_var, width=40)
        task_discription_entry.grid(row=1, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # Статус задачи
        ttk.Label(input_task_frame, text="Статус задачи:").grid(row=2, column=0, sticky="w", pady=(10, 0))
        self.task_status_var = tk.StringVar()
        options_status = ["Новая", "В процессе", "Завершено"]
        combobox = ttk.Combobox(input_task_frame, values=options_status, state="readonly", width=37, textvariable=self.task_status_var)
        combobox.grid(row=2, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # Назначить сотрудника
        ttk.Label(input_task_frame, text="Назначить сотрудника:").grid(row=3, column=0, sticky="w", pady=(10, 0))
        self.task_employee_var = tk.StringVar()
        options_emp = load_employee_df()['name'].tolist()
        combobox = ttk.Combobox(input_task_frame, values=options_emp, state="readonly", width=37, textvariable=self.task_employee_var)
        combobox.grid(row=3, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # Кнопка "Добавить"
        add_btn = ttk.Button(input_task_frame, text="Добавить задачу", command=self.add_task)
        add_btn.grid(row=4, column=0, columnspan=3, pady=(15, 0))

        # Кнопка "Обновить"
        add_btn = ttk.Button(input_task_frame, text="Обновить задачу", command=self.upd_task)
        add_btn.grid(row=4, column=1, columnspan=3, padx=(150,0), pady=(15, 0))

         # === Таблица задач ===
        task_frame = ttk.LabelFrame(task_frame, text=" 📜 Сисок задач ", padding=(10, 10))
        task_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Создаём Treeview (таблицу)
        columns = ("task_name", "task_description", "task_status", "task_employee")
        self.task_frame_tree = ttk.Treeview(task_frame, columns=columns, show="headings", height=12)
        self.task_frame_tree.bind("<<TreeviewSelect>>", self.item_task_selected)

        # Заголовки
        self.task_frame_tree.heading("task_name", text="Задача", command=lambda: self.sort_task(0, False))
        self.task_frame_tree.heading("task_description", text="Описание задачи", command=lambda: self.sort_task(1, False))
        self.task_frame_tree.heading("task_status", text="Статус", command=lambda: self.sort_task(2, False))
        self.task_frame_tree.heading("task_employee", text="Назначенный сотрудник", command=lambda: self.sort_task(3, False))

        # Ширина колонок
        self.task_frame_tree.column("task_name", width=200, anchor="center")
        self.task_frame_tree.column("task_description", width=300, anchor="center")
        self.task_frame_tree.column("task_status", width=50, anchor="center")
        self.task_frame_tree.column("task_employee", width=150)

        # Полоса прокрутки
        scrollbart = ttk.Scrollbar(task_frame, orient="vertical", command=self.task_frame_tree.yview)
        self.task_frame_tree.configure(yscroll=scrollbart.set)
        
        # Размещение
        self.task_frame_tree.pack(side="left", fill="both", expand=True)
        self.task_frame_tree.pack(side="right", fill="y")

    def create_employee(self, notebook):
        employee_frame = ttk.Frame(notebook)
        notebook.add(employee_frame, text="Сотрудники")

        # === Верхняя панель: форма ввода ===
        input_emp_frame = ttk.LabelFrame(employee_frame, text=" ➕ Добавить сотрудника", padding=(10, 10))
        input_emp_frame.pack(fill="x", padx=30, pady=(10, 5))

        # ФИО сотрудника
        ttk.Label(input_emp_frame, text="ФИО сотрудника:").grid(row=0, column=0, sticky="w", pady=(10, 0))
        self.emp_name_var = tk.StringVar()
        emp_name_entry = ttk.Entry(input_emp_frame, textvariable=self.emp_name_var, width=40)
        emp_name_entry.grid(row=0, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # Должность сотрудника
        ttk.Label(input_emp_frame, text="Должность сотрудника:").grid(row=1, column=0, sticky="w", pady=(10, 0))
        self.emp_position_var = tk.StringVar()
        emp_position_entry = ttk.Entry(input_emp_frame, textvariable=self.emp_position_var, width=40)
        emp_position_entry.grid(row=1, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # Зарплата сотрудника
        ttk.Label(input_emp_frame, text="Зарплата сотрудника:").grid(row=2, column=0, sticky="w", pady=(10, 0))
        self.emp_salary_var = tk.StringVar()
        emp_salary_entry = ttk.Entry(input_emp_frame, textvariable=self.emp_salary_var, width=40)
        emp_salary_entry.grid(row=2, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # количество отработанных часов сотрудника
        ttk.Label(input_emp_frame, text="Количество часов:").grid(row=3, column=0, sticky="w", pady=(10, 0))
        self.emp_hours_worked_var = tk.StringVar()
        emp_hours_worked_entry = ttk.Entry(input_emp_frame, textvariable=self.emp_hours_worked_var, width=40)
        emp_hours_worked_entry.grid(row=3, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # email сотрудника
        ttk.Label(input_emp_frame, text="Email:").grid(row=4, column=0, sticky="w", pady=(10, 0))
        self.emp_email_var = tk.StringVar()
        emp_email_entry = ttk.Entry(input_emp_frame, textvariable=self.emp_email_var, width=40)
        emp_email_entry.grid(row=4, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        # Кнопка "Добавить"
        add_btn = ttk.Button(input_emp_frame, text=" Добавить сотрудника", command=self.add_emp)
        add_btn.grid(row=5, column=0, columnspan=3, pady=(15, 0))

        # === Таблица сотрудников ===
        employee_frame = ttk.LabelFrame(employee_frame, text=" 📜 Список сотрудников ", padding=(10, 10))
        employee_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Создаём Treeview (таблицу)
        columns = ("emp_name", "emp_position", "emp_salary", "emp_hours_worked", "emp_email")
        self.emp_frame_tree = ttk.Treeview(employee_frame, columns=columns, show="headings", height=12)

        # Заголовки
        self.emp_frame_tree.heading("emp_name", text="ФИО", command=lambda: self.sort_emp(0, False))
        self.emp_frame_tree.heading("emp_position", text="Должность", command=lambda: self.sort_emp(1, False))
        self.emp_frame_tree.heading("emp_salary", text="Зарплата", command=lambda: self.sort_emp(2, False))
        self.emp_frame_tree.heading("emp_hours_worked", text="Количество часов", command=lambda: self.sort_emp(3, False))
        self.emp_frame_tree.heading("emp_email", text="Email", command=lambda: self.sort_emp(4, False))

        # Ширина колонок
        self.emp_frame_tree.column("emp_name", width=200, anchor="center")
        self.emp_frame_tree.column("emp_position", width=200, anchor="center")
        self.emp_frame_tree.column("emp_salary", width=100, anchor="center")
        self.emp_frame_tree.column("emp_hours_worked", width=50)
        self.emp_frame_tree.column("emp_email", width=150)

        # Полоса прокрутки
        scrollbar = ttk.Scrollbar(employee_frame, orient="vertical", command=self.emp_frame_tree.yview)
        self.emp_frame_tree.configure(yscroll=scrollbar.set)
        
        # Размещение
        self.emp_frame_tree.pack(side="left", fill="both", expand=True)
        self.emp_frame_tree.pack(side="right", fill="y")

    def add_proj (self):
        """Добавляет новый проект после валидации."""
        try:
            # 1. Получаем и валидируем данные
            proj_title = validate_title(self.project_title_var.get())
            proj_goal = self.proj_goal_var.get().strip()
            proj_start_date = validate_date(self.start_proj_date_var.get())
            proj_end_date = validate_date(self.end_proj_date_var.get())
            
            # 2. Создаём объект
            project = Project(
                proj_title,
                proj_goal,
                proj_start_date,
                proj_end_date                
            )

            # 3. Сохраняем
            save_projects(project)
            self.projects.append(project)

            # 4. Обновляем интерфейс
            self.refresh_projects_table()
            self.clear_project_fields()

            messagebox.showinfo("Успех", f"Проект добавлен:\n{project}")

        except Exception as e:
            messagebox.showerror("Ошибка ввода", f"Не удалось добавить проект:\n{e}")

    def add_task (self):
        """Добавляет новую задачу после валидации."""
        try:
            # 1. Получаем и валидируем данные
            task_title = validate_title(self.task_title_var.get())
            task_description = validate_title(self.task_title_var.get())
            task_status = self.task_status_var.get()
            task_employee = self.task_employee_var.get()

            # 2. Создаём объект
            task = Task(
                task_title,
                task_description,
                task_status,
                task_employee
            )

            # 3. Сохраняем
            save_tasks(task)
            self.tasks.append(task)

            # 4. Обновляем интерфейс
            self.refresh_task_table()
            self.clear_task_fields()

            messagebox.showinfo("Успех", f"Задача добавлена:\n{task}")

        except Exception as e:
            messagebox.showerror("Ошибка ввода", f"Не удалось добавить задачу:\n{e}")

    def add_emp (self):
        """Добавляет нового сотрудника после валидации."""
        try:
            # 1. Получаем и валидируем данные
            emp_name = validate_title(self.emp_name_var.get())
            emp_position = validate_title(self.emp_position_var.get())
            emp_salary = self.emp_salary_var.get()
            emp_hours_worked = self.emp_hours_worked_var.get()
            emp_email = check_emails(self.emp_email_var.get())

            # 2. Создаём объект
            emp = Employee(
                emp_name,
                emp_position,
                emp_salary,
                emp_hours_worked,
                emp_email
            )

            # 3. Сохраняем
            save_employee(emp)
            self.employees.append(emp)

            # 4. Обновляем интерфейс
            self.refresh_emp_table()
            self.clear_emp_fields()

            messagebox.showinfo("Успех", f"Сотрудник добавлен:\n{emp}")

        except Exception as e:
            messagebox.showerror("Ошибка ввода", f"Не удалось добавить задачу:\n{e}")

    def clear_task_fields(self):
        """Очищает поля ввода."""
        self.task_title_var.set("")
        self.task_discription_var.set("")
        self.task_status_var.set("")
        self.task_employee_var.set("")
    
    def clear_project_fields(self):
        """Очищает поля ввода."""
        self.project_title_var.set("")
        self.proj_goal_var.set("")
        self.start_proj_date_var.set("2026-01-10")
        self.end_proj_date_var.set("2026-12-31")
        
    def clear_emp_fields(self):
        """Очищает поля ввода."""
        self.emp_name_var.set("")
        self.emp_position_var.set("")
        self.emp_salary_var.set(0)
        self.emp_hours_worked_var.set(0)
        self.emp_email_var.set("")

    def refresh_projects_table(self):
        """Обновляет таблицу проектов"""
        # Очищаем текущие строки
        for item in self.proj_tree.get_children():
            self.proj_tree.delete(item)
        self.projects = load_projects()
        # Добавляем все операции
        for p in self.projects:
            self.proj_tree.insert("", "end", values=(
                p.title,
                p.goal,
                p.start_date,
                p.end_date,
                p.tasks
            ))

    def refresh_task_table(self):
        """Обновляет таблицу задач"""
        # Очищаем текущие строки
        for item in self.task_frame_tree.get_children():
            self.task_frame_tree.delete(item)

        self.task = load_tasks()
        # Добавляем все операции
        for t in self.task:
            self.task_frame_tree.insert("", "end", values=(
                t.title,
                t.description,
                t.status,
                t.assigned_employee,
            ))

        # Скролл вниз (к новой задаче)
        self.task_frame_tree.yview_moveto(1.0)

    def refresh_emp_table(self):
        """Обновляет таблицу сотрудников"""
        # Очищаем текущие строки
        for item in self.emp_frame_tree.get_children():
            self.emp_frame_tree.delete(item)

        # Добавляем все операции
        for e in self.employees:
            self.emp_frame_tree.insert("", "end", values=(
                e.name,
                e.position,
                e.salary,
                e.hours_worked,
                e.emails
            ))

        # Скролл вниз (к новой задаче)
        self.emp_frame_tree.yview_moveto(1.0)

    def sort_proj(self, col, reverse):
      # получаем все значения столбцов в виде отдельного списка
      l = [(self.proj_tree.set(k, col), k) for k in self.proj_tree.get_children("")]
      # сортируем список
      l.sort(reverse=reverse)
     # переупорядочиваем значения в отсортированном порядке
      for index,  (_, k) in enumerate(l):
           self.proj_tree.move(k, "", index)
      # в следующий раз выполняем сортировку в обратном порядке
      self.proj_tree.heading(col, command=lambda: self.sort_proj(col, not reverse))

    def sort_task(self, col, reverse):
      # получаем все значения столбцов в виде отдельного списка
      l = [(self.task_frame_tree.set(k, col), k) for k in self.task_frame_tree.get_children("")]
      # сортируем список
      l.sort(reverse=reverse)
     # переупорядочиваем значения в отсортированном порядке
      for index,  (_, k) in enumerate(l):
           self.task_frame_tree.move(k, "", index)
      # в следующий раз выполняем сортировку в обратном порядке
      self.task_frame_tree.heading(col, command=lambda: self.sort_task(col, not reverse))

    def sort_emp(self, col, reverse):
      # получаем все значения столбцов в виде отдельного списка
      l = [(self.emp_frame_tree.set(k, col), k) for k in self.emp_frame_tree.get_children("")]
      # сортируем список
      l.sort(reverse=reverse)
     # переупорядочиваем значения в отсортированном порядке
      for index,  (_, k) in enumerate(l):
           self.emp_frame_tree.move(k, "", index)
      # в следующий раз выполняем сортировку в обратном порядке
      self.emp_frame_tree.heading(col, command=lambda: self.sort_emp(col, not reverse))

    def upd_proj (self):
        """обновляет список проектов после валидации."""
        try:
            # 1. Получаем и валидируем данные
            proj_title = validate_title(self.project_title_var.get())
            proj_goal = self.proj_goal_var.get().strip()
            proj_start_date = validate_date(self.start_proj_date_var.get())
            proj_end_date = validate_date(self.end_proj_date_var.get())
            

            # 2. Создаём объект
            project = Project(
                proj_title,
                proj_goal,
                proj_start_date,
                proj_end_date,
            )

            # 3. Сохраняем
            upd_projects(self.row_id, project)
            self.projects.append(project)

            # 4. Обновляем интерфейс
            self.refresh_projects_table()
            self.clear_project_fields()

            messagebox.showinfo("Успех", f"Проект добавлен:\n{project}")

        except Exception as e:
            messagebox.showerror("Ошибка ввода", f"Не удалось добавить проект:\n{e}")

    def upd_task (self):
        """обновляет список проектов после валидации."""
        try:
            # 1. Получаем и валидируем данные
            task_title = validate_title(self.task_title_var.get())
            task_description = validate_title(self.task_title_var.get())
            task_status = self.task_status_var.get()
            task_employee = self.task_employee_var.get()
            

            # 2. Создаём объект
            task = Task(
                task_title,
                task_description,
                task_status,
                task_employee
            )

            # 3. Сохраняем
            upd_task(self.task_row_id, task)
            self.task.append(task)

            # 4. Обновляем интерфейс
            self.refresh_task_table()
            self.clear_task_fields()

            messagebox.showinfo("Успех", f"Задача обновлена:\n{task}")

        except Exception as e:
            messagebox.showerror("Ошибка ввода", f"Не удалось изменить задачу:\n{e}")

    def item_selected(self,event):
        selected_project = ""
        for selected_project in self.proj_tree.selection():
            self.row_id = self.proj_tree.index(self.proj_tree.selection())
            item = self.proj_tree.item(selected_project)
            project_sel = item["values"]
            self.project_title_var.set(project_sel[0])
            self.proj_goal_var.set(project_sel[1])
            self.start_proj_date_var.set(project_sel[2])
            self.end_proj_date_var.set(project_sel[3])

    def item_task_selected(self,event):
        selected_task = ""
        for selected_task in self.task_frame_tree.selection():
            self.task_row_id = self.task_frame_tree.index(self.task_frame_tree.selection())
            item = self.task_frame_tree.item(selected_task)
            task_sel = item["values"]
            self.task_title_var.set(task_sel[0])
            self.task_discription_var.set(task_sel[1])
            self.task_status_var.set(task_sel[2])
            self.task_employee_var.set(task_sel[3])

    def click(self):
        window = tk.Toplevel()  # Используем Toplevel вместо Tk
        window.title("Прикрепление задачи")
        window.geometry("400x150")

        select_frame = ttk.LabelFrame(window, text="Выбор прикрепляемой задачи", padding=(10, 10))
        select_frame.pack(fill="x", padx=10, pady=(10, 5))
        
        # выбрать задачу
        ttk.Label(select_frame, text="Выбрать задачу:").grid(row=0, column=0, sticky="w", pady=(10, 0))
        proj_task_assign_var = tk.StringVar()  # Локальная переменная
        options_task = load_task_df()['title'].tolist()
        combobox = ttk.Combobox(select_frame, values=options_task, state="readonly", width=37, 
                            textvariable=proj_task_assign_var)
        combobox.grid(row=0, column=1, sticky="w", pady=(10, 0), padx=(10, 0))

        as_task_button = ttk.Button(select_frame, text="Прикрепить задачу", 
                                command=lambda: self.as_task_proj(proj_task_assign_var.get(), window))
        as_task_button.grid(row=1, column=0, columnspan=3, padx=(15,0), pady=(15, 0))

        close_button = ttk.Button(select_frame, text="Закрыть окно", command=window.destroy)
        close_button.grid(row=1, column=1, columnspan=3, padx=(150,0), pady=(15, 0))

    def as_task_proj(self, task_title, window=None):
        """назначает таск проекту после валидации."""
        try:
            if not task_title:
                raise ValueError("Выберите задачу для прикрепления")
            
            if not hasattr(self, 'row_id') or self.row_id is None:
                raise ValueError("Сначала выберите проект в таблице проектов")
            
            # Получаем текущий проект
            current_project = self.projects[self.row_id]
            
            # Проверяем, не прикреплена ли уже эта задача
            existing_tasks = current_project.tasks
            if task_title in existing_tasks:
                raise ValueError(f"Задача '{task_title}' уже прикреплена к проекту")
            
            # Добавляем задачу к проекту (просто строку)
            current_project.add_task(task_title)
            
            # Сохраняем обновленный проект
            upd_projects(self.row_id, current_project)
            
            # Перезагружаем проекты
            self.projects = load_projects()
            
            # Обновляем таблицу
            self.refresh_projects_table()
            
            messagebox.showinfo("Успех", f"Задача '{task_title}' прикреплена к проекту")
            
            if window:
                window.destroy()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось прикрепить задачу:\n{e}")

    def create_reports(self, notebook):
            """Создает вкладку с отчетами"""
            reports_frame = ttk.Frame(notebook)
            notebook.add(reports_frame, text="Отчеты")
            
            # === Панель управления отчетами ===
            control_frame = ttk.LabelFrame(reports_frame, text=" 📊 Управление отчетами", padding=(10, 10))
            control_frame.pack(fill="x", padx=10, pady=(10, 5))
            
            # Кнопки для генерации отчетов
            btn_top_hours = ttk.Button(control_frame, text="Топ 5 занятых сотрудников", 
                                    command=self.show_top_hours_report)
            btn_top_hours.grid(row=0, column=0, padx=5, pady=5)
            
            btn_top_salary = ttk.Button(control_frame, text="Топ 5 высокооплачиваемых", 
                                    command=self.show_top_salary_report)
            btn_top_salary.grid(row=0, column=1, padx=5, pady=5)
            
            # === Текстовое поле для отчетов ===
            report_text_frame = ttk.LabelFrame(reports_frame, text=" 📄 Текстовый отчет", padding=(10, 10))
            report_text_frame.pack(fill="both", expand=True, padx=10, pady=5)
            
            self.report_text = tk.Text(report_text_frame, height=10, wrap=tk.WORD)
            scrollbar = ttk.Scrollbar(report_text_frame, orient="vertical", command=self.report_text.yview)
            self.report_text.configure(yscroll=scrollbar.set)
            
            self.report_text.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # === Область для графиков ===
            graph_frame = ttk.LabelFrame(reports_frame, text=" 📈 Графики", padding=(10, 10))
            graph_frame.pack(fill="both", expand=True, padx=10, pady=5)
            
            self.graph_canvas_frame = ttk.Frame(graph_frame)
            self.graph_canvas_frame.pack(fill="both", expand=True)

    def show_top_hours_report(self):
        """Показывает отчет по топ 5 занятых сотрудников"""
        # Получаем сотрудников
        employees = self.employees
        
        # Сортируем по часам (по убыванию)
        sorted_employees = sorted(employees, key=lambda x: float(x.hours_worked), reverse=True)
        top_5 = sorted_employees[:5]
        
        # Формируем текстовый отчет
        report_text = "ТОП 5 самых занятых сотрудников:\n"
        report_text += "=" * 50 + "\n"
        
        for i, emp in enumerate(top_5, 1):
            report_text += f"{i}. {emp.name} - {emp.hours_worked} часов\n"
            report_text += f"   Должность: {emp.position}\n"
            report_text += f"   Зарплата: {emp.salary} руб.\n"
            report_text += "-" * 30 + "\n"
        
        # Выводим текст
        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(1.0, report_text)
        
        # Строим график
        self.plot_top_hours_chart(top_5)

    def show_top_salary_report(self):
        """Показывает отчет по топ 5 высокооплачиваемых сотрудников"""
        # Получаем сотрудников
        employees = self.employees
        
        # Сортируем по зарплате (по убыванию)
        sorted_employees = sorted(employees, key=lambda x: float(x.salary), reverse=True)
        top_5 = sorted_employees[:5]
        
        # Формируем текстовый отчет
        report_text = "ТОП 5 высокооплачиваемых сотрудников:\n"
        report_text += "=" * 50 + "\n"
        
        for i, emp in enumerate(top_5, 1):
            report_text += f"{i}. {emp.name} - {emp.salary} руб.\n"
            report_text += f"   Должность: {emp.position}\n"
            report_text += f"   Отработано часов: {emp.hours_worked}\n"
            report_text += f"   Расчетная ЗП: {emp.calculate_pay()} руб.\n"
            report_text += "-" * 30 + "\n"
        
        # Выводим текст
        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(1.0, report_text)
        
        # Строим график
        self.plot_top_salary_chart(top_5)

    def plot_top_hours_chart(self, top_employees):
        """Строит график топ сотрудников по часам"""
        # Очищаем предыдущий график
        for widget in self.graph_canvas_frame.winfo_children():
            widget.destroy()
        
        # Подготавливаем данные
        names = [emp.name for emp in top_employees]
        hours = [float(emp.hours_worked) for emp in top_employees]
        
        # Создаем график
        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.bar(names, hours, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
        
        ax.set_title('Топ 5 самых занятых сотрудников', fontsize=14, fontweight='bold')
        ax.set_xlabel('Сотрудники')
        ax.set_ylabel('Отработанные часы')
        ax.set_ylim(0, max(hours) * 1.2)
        
        # Добавляем значения на столбцы
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{height:.1f}', ha='center', va='bottom')
        
        plt.xticks(rotation=15)
        plt.tight_layout()
        
        # Встраиваем в Tkinter
        canvas = FigureCanvasTkAgg(fig, self.graph_canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def plot_top_salary_chart(self, top_employees):
        """Строит график топ сотрудников по зарплате"""
        # Очищаем предыдущий график
        for widget in self.graph_canvas_frame.winfo_children():
            widget.destroy()
        
        # Подготавливаем данные
        names = [emp.name for emp in top_employees]
        salaries = [float(emp.salary) for emp in top_employees]
        
        # Создаем график
        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.bar(names, salaries, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
        
        ax.set_title('Топ 5 высокооплачиваемых сотрудников', fontsize=14, fontweight='bold')
        ax.set_xlabel('Сотрудники')
        ax.set_ylabel('Зарплата (руб.)')
        ax.set_ylim(0, max(salaries) * 1.2)
        
        # Добавляем значения на столбцы
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{height:,.0f}'.replace(',', ' '), ha='center', va='bottom')
        
        plt.xticks(rotation=15)
        plt.tight_layout()
        
        # Встраиваем в Tkinter
        canvas = FigureCanvasTkAgg(fig, self.graph_canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

