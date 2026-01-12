from task import Task

class Project:
        def __init__(self, title, goal, start_date, end_date):
            self.title = title
            self.goal = goal
            self.start_date = start_date
            self.end_date = end_date
            self.tasks = []
        
    
        def add_task(self, task):
            if isinstance(task, str):
                self.tasks.append(task)
            elif hasattr(task, 'title'):
                self.tasks.append(task.title)
            else:
                self.tasks.append(str(task))

        
        def project_progress(self):
            print(f"Проект: {self.title}")
            zav = 0
            for task in self.tasks:
                 if task.status == "Завершено": zav = zav + 1
                 print (f"{task.title} - {task.status}")
            print (f"{self.title} завершен на {zav/len(self.tasks)*100:.2f} %")
            return f"{zav/len(self.tasks)*100:.2f}"


        def print_project_details(self):
            print(f"Проект: {self.title}")
            for task in self.tasks:
                print(f"- {task.title}, {task.assigned_employee.name}, {task.status}")
        
        def __repr__(self):
            tasks_str = ', '.join(str(task) for task in self.tasks) if self.tasks else ''
            return f"{self.title},{self.goal},{self.start_date},{self.end_date},{tasks_str}"

        def to_dict(self):
            # Собираем названия задач
            task_titles = []
            for task in self.tasks:
                if isinstance(task, str):
                    task_titles.append(task)
                elif hasattr(task, 'title'):
                    task_titles.append(task.title)
                else:
                    task_titles.append(str(task))
            
            # Объединяем через запятую
            tasks_str = ", ".join(task_titles) if task_titles else ""
            
            return {
                "title": self.title,
                "goal": self.goal,
                "start_date": self.start_date,
                "end_date": self.end_date,
                "tasks": tasks_str
            }
