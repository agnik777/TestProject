def discriminant(a, b, c):
    """
    функция для нахождения дискриминанта
    """
    return b ** 2 - 4 * a * c

def solution(a, b, c):
    """
    функция для нахождения корней уравнения
    """
    discr = discriminant(a, b, c)
    if discr < 0:
        return 'корней нет'
    elif discr == 0:
        return - b / (2 * a)
    else:
        x1 = (- b + discr ** 0.5) / (2 * a)
        x2 = (- b - discr ** 0.5) / (2 * a)
        return [x1, x2]


if __name__ == '__main__':
    print(solution(1, 8, 15))
