import pytest

# импортируем класс HobbitsPriorityStatus из файла miles.py
from miles import HobbitsPriorityStatus

class TestHobbitsPriorityStatus:

    # добавь декоратор
    @pytest.mark.parametrize("hobbit_name, expected_status", [
        ('Фродо', 'Platinum'),
        ('Сэм', 'Gold'),
        ('Мэри', 'Silver'),
        ('Пиппин', 'Silver')
    ])
    def test_priority_status(self, hobbit_name, expected_status): # передай параметры из декоратора в функцию
        assert HobbitsPriorityStatus().get_status(hobbit) == priority_status
