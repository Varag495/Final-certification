import unittest
import sys
from employee import Employee
from task import Task
from project import Project
from valid import check_emails, validate_date

class TestEmployee(unittest.TestCase):
    def test_create_employee(self):
        """Тест создания сотрудника"""
        emp = Employee("Иван", "Разработчик", "100000", "160", ["test@mail.com"])
        self.assertEqual(emp.name, "Иван")
        self.assertEqual(emp.position, "Разработчик")
        self.assertEqual(emp.calculate_pay(), 100000.0)
    
    def test_add_hours(self):
        """Тест добавления часов"""
        emp = Employee("Иван", "Разработчик", "100000", "160")
        emp.add_hours(40)
        self.assertEqual(float(emp.hours_worked), 200)
        self.assertEqual(emp.calculate_pay(), 125000.0) 

class TestTask(unittest.TestCase):
    """Минимальные тесты для Task"""
    
    def test_create_task(self):
        """Тест создания задачи"""
        task = Task("Задача 1", "Описание", "Новая")
        self.assertEqual(task.title, "Задача 1")
        self.assertEqual(task.description, "Описание")
        self.assertEqual(task.status, "Новая")
    
    def test_mark_complete(self):
        """Тест завершения задачи"""
        task = Task("Задача 1", "Описание", "Новая")
        task.mark_complete()
        self.assertEqual(task.status, "Завершено")

class TestProject(unittest.TestCase):
    """Минимальные тесты для Project"""
    
    def test_create_project(self):
        """Тест создания проекта"""
        project = Project("Проект 1", "Цель", "2024-01-01", "2024-12-31")
        self.assertEqual(project.title, "Проект 1")
        self.assertEqual(project.goal, "Цель")
        self.assertEqual(len(project.tasks), 0)
    
    def test_add_task(self):
        """Тест добавления задачи в проект"""
        project = Project("Проект 1", "Цель", "2024-01-01", "2024-12-31")
        project.add_task("Задача 1")
        self.assertEqual(len(project.tasks), 1)
        self.assertEqual(project.tasks[0], "Задача 1")

class TestValid(unittest.TestCase):
    """Тесты функций валидации"""
    
    def test_check_emails(self):
        """Тест поиска email"""
        text = "Пишите на test@mail.com и test2@mail.ru"
        emails = check_emails(text)
        self.assertEqual(emails, ["test@mail.com", "test2@mail.ru"])
    
    def test_validate_date(self):
        """Тест валидации даты"""
        date = validate_date("2024-12-31")
        self.assertEqual(date, "2024-12-31")

class TestDataAnalysis(unittest.TestCase):
    """Минимальные тесты анализа данных"""
    
    def test_top_employees_by_hours(self):
        """Тест поиска топ сотрудников по часам"""
        # Создаем тестовых сотрудников
        emp1 = Employee("Иван", "Разработчик", "100000", "200")  # 200 часов
        emp2 = Employee("Мария", "Менеджер", "120000", "180")    # 180 часов
        emp3 = Employee("Петр", "Тестер", "80000", "220")        # 220 часов
        
        employees = [emp1, emp2, emp3]
        
        # Сортируем по часам (по убыванию)
        sorted_emps = sorted(employees, key=lambda x: float(x.hours_worked), reverse=True)
        
        # Проверяем сортировку
        self.assertEqual(sorted_emps[0].name, "Петр")    # 220 часов
        self.assertEqual(sorted_emps[1].name, "Иван")    # 200 часов
        self.assertEqual(sorted_emps[2].name, "Мария")   # 180 часов
    
    def test_top_employees_by_salary(self):
        """Тест поиска топ сотрудников по зарплате"""
        # Создаем тестовых сотрудников
        emp1 = Employee("Иван", "Разработчик", "100000", "160")
        emp2 = Employee("Мария", "Менеджер", "120000", "160")
        emp3 = Employee("Петр", "Тестер", "80000", "160")
        
        employees = [emp1, emp2, emp3]
        
        # Сортируем по зарплате (по убыванию)
        sorted_emps = sorted(employees, key=lambda x: float(x.salary), reverse=True)
        
        # Проверяем сортировку
        self.assertEqual(sorted_emps[0].name,"Мария")    # 120000
        self.assertEqual(sorted_emps[1].name, "Иван")     # 100000
        self.assertEqual(sorted_emps[2].name, "Петр")     # 80000

def run_simple_tests():
    """Простой запуск тестов"""
    print(" Запуск простых тестов...")
    
    # Тест Employee
    print("\n1. Тестируем Employee:")
    emp = Employee("Тест", "Должность", "1000", "100")
    print(f"   ✓ Создан: {emp.name}, {emp.position}")
    print(f"   ✓ ЗП: {emp.calculate_pay()} руб.")
    
    # Тест Task
    print("\n2. Тестируем Task:")
    task = Task("Тест задача", "Описание", "Новая")
    print(f"   ✓ Создана: {task.title}")
    task.mark_complete()
    print(f"   ✓ Статус: {task.status}")
    
    # Тест Project
    print("\n3. Тестируем Project:")
    project = Project("Тест проект", "Цель", "2024-01-01", "2024-12-31")
    project.add_task("Тест задача")
    print(f"   ✓ Проект: {project.title}")
    print(f"   ✓ Задач: {len(project.tasks)}")
    
    # Тест анализа данных
    print("\n4. Тестируем анализ данных:")
    emp1 = Employee("А", "Должность", "50000", "100")
    emp2 = Employee("Б", "Должность", "60000", "200")
    emps = [emp1, emp2]
    
    sorted_by_salary = sorted(emps, key=lambda x: float(x.salary), reverse=True)
    print(f"   ✓ Топ по зарплате: {sorted_by_salary[0].name}")
    
    sorted_by_hours = sorted(emps, key=lambda x: float(x.hours_worked), reverse=True)
    print(f"   ✓ Топ по часам: {sorted_by_hours[0].name}")
    
    print("\n Все простые тесты пройдены!")

if __name__ == "__main__":
    # Простой режим для быстрой проверки
    if len(sys.argv) > 1 and sys.argv[1] == "--simple":
        import sys
        run_simple_tests()
    else:
        # Запуск через unittest
        unittest.main()