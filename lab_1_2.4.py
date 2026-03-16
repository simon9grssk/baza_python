class Dog:
    species = "Canis familiaris"
    def __init__(self, name=None, age=None, love_food=None, some=None):
        self.name = name
        self.age = age
        self.love_food = love_food
        self.some = some

    def set_data(self, name, age, love_food, some):
        self.name = name
        self.age = age
        self.love_food = love_food
        self.some = some

    def plzprint_get_data(self):
        print(f"Имя моего пёсика: {self.name}, Возраст моего пса: {self.age}, Любимая еда: {self.love_food}, Характер: {self.some}")

    @staticmethod
    def general_info():
        print("Собаки – верные домашние животные, которые любят играть и получать внимание.")

    @classmethod
    def species_info(cls):
        print(f"Все собаки относятся к виду: {cls.species}")


dog1 = Dog()
dog1.set_data("Dina", 5, "Мясо", "Не любит играть")
dog2 = Dog("Luna", 3, "Курица", "Очень любит играть")
dog1.plzprint_get_data()
dog2.plzprint_get_data()
Dog.general_info()
Dog.species_info()
dog1.species_info()