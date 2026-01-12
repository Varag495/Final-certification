from valid import check_emails

class Employee:
    def __init__(
        self,
        name: str,
        position: str,
        salary: str,
        hours_worked: str,
        emails=[]
        ):

        if  int(salary) <= 0:
            raise ValueError ("Зарплата должна быть больше!")
        
        if int(hours_worked) <= 0:
            raise ValueError ("Длительность работ должна быть больше 0")
        
        self.name = name
        self.position = position
        self.salary = salary
        self.hours_worked = hours_worked
        self.emails = emails

    def add_hours(self, hours: float):
        # Преобразуем hours_worked в число, если это строка
        current_hours = float(self.hours_worked) if isinstance(self.hours_worked, str) else self.hours_worked
        new_hours = current_hours + hours
        self.hours_worked = str(new_hours)  # Сохраняем как строку
    
    def calculate_pay(self):
        return round(self.salary/160*self.hours_worked,2)
    
    def add_email(self, email):
        add_email_list = check_emails(email)
        for add_email_list in add_email_list:
            self.emails.append(add_email_list)

    
    def __repr__(self):
        return f"{self.name},{self.salary},{self.hours_worked},{self.emails}"

    def to_dict(self):
        em_str = ""
        if self.emails is not None:
            em_str = ', '.join(self.emails)
        return {
            "name": self.name,
            "position": self.position,
            "salary": self.salary,
            "hours_worked": self.hours_worked,
            "emails": em_str
            }
    def calculate_pay(self):
        # Преобразуем salary в число, если это строка
        salary = float(self.salary) if isinstance(self.salary, str) else self.salary
        hours = float(self.hours_worked) if isinstance(self.hours_worked, str) else self.hours_worked
        return round(salary/160*hours, 2)