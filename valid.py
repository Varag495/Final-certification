import re

def check_emails(text):
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}' # условие поиска email-ов
    emails = re.findall(email_pattern, text) # Находим все совпадения в тексте
    return emails

def validate_date(date_str: str) -> str:
    """
    Проверяет, что дата в формате YYYY-MM-DD с помощью регулярного выражения.
    """
    if not isinstance(date_str, str):
        raise ValueError("Дата должна быть строкой")
    
    date_str = date_str.strip()
    if not date_str:
        raise ValueError("Дата не может быть пустой")
    
    # Регулярное выражение: 4 цифры, дефис, 2 цифры, дефис, 2 цифры
    if not re.fullmatch(r"^\d{4}-\d{2}-\d{2}$", date_str):
        raise ValueError("Дата должна быть в формате ГГГГ-ММ-ДД (например, 2025-12-23)")
    
    # Дополнительная проверка: реальная дата (например, не 2025-99-99)
    from datetime import datetime
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Дата некорректна (например, 31 февраля)")
    
    return date_str

def validate_title(title_str:str) -> str:
    """
    Проверяет и очищает категорию.
    Не допускает пустые строки и только пробелы.
    """
    if not isinstance(title_str, str):
        raise ValueError("Наименование должно быть строкой")
    
    title_str = title_str.strip()
    if not title_str:
        raise ValueError("Имя проекта не может быть пустым")
    
    # Опционально: запретить спецсимволы (оставить только буквы, цифры, пробелы, дефисы)
    if re.search(r"[^а-яА-Яa-zA-Z0-9\s\-]", title_str):
        raise ValueError("Имя проекта может содержать только буквы, цифры, пробелы и дефисы")
    
    return title_str
