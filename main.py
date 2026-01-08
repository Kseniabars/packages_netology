from application.people import get_employees
from application.salary import calculate_salary
from datetime import datetime
if __name__ == '__main__':
    print(get_employees(7))
    print(calculate_salary('Alex Wen'))
    print(datetime.now())
