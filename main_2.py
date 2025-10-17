def check_month(month: int):
    result = 'Некорректный номер месяца'
    if month >=1 and month <= 12:
        if month >=3 and month <= 5:
            result = 'Весна'
        elif month >=6 and month <= 8:
            result = 'Лето'
        elif month >=9 and month <= 11:
            result = 'Осень'
        else:
            result = 'Зима'
    return result

