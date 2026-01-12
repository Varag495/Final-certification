from employee import Employee


class Task:
    def __init__(
            self, 
            title: str,
            description: str,
            status: str,
            assigned_employee =""
            ):

        if status not in ("Новая", "В процессе", "Завершено"):
            raise ValueError("Статус только Новая, В процессе или Завершено")
                
        self.title = title
        self.description = description
        self.status = status
        self.assigned_employee = assigned_employee
    
    def assign_employee(self, employee):
        self.assigned_employee = employee
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "assigned_employee": self.assigned_employee
            }
    
    def mark_complete(self):
        self.status = "Завершено"
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "assigned_employee": self.assigned_employee
            }
    
    def __repr__(self):
        return f"{self.title},{self.description},{self.status},{self.assigned_employee}"
    
    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "assigned_employee": self.assigned_employee
            }