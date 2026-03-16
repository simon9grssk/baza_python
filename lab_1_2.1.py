class Calculator:
    def __init__(self):
        self.a = None
        self.b = None

    def input_numbers(self):
        """Функция для ввода двух чисел с проверкой"""
        while True:
            try:
                self.a = int(input("Введите первое число: "))
                self.b = int(input("Введите второе число: "))
                break
            except ValueError:
                print("Ошибка: введено не число! Попробуйте снова.")

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b != 0:
            return self.a / self.b
        else:
            return "Ошибка: деление на ноль!"

    def nod(self):
        """Наибольший общий делитель"""
        a, b = self.a, self.b
        while b != 0:
            a, b = b, a % b
        return a

    def nok(self):
        """Наименьшее общее кратное"""
        return abs(self.a * self.b) // self.nod()
calc = Calculator()
calc.input_numbers()
print("Сумма:", calc.add())
print("Разность:", calc.subtract())
print("Произведение:", calc.multiply())
print("Деление:", calc.divide())
print("НОД:", calc.nod())
print("НОК:", calc.nok())