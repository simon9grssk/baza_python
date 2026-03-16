class Car:
    def __init__(self, name, color, speed=0, is_police=False):
        self.name = name        
        self.color = color      
        self.speed = speed      
        self.is_police = is_police  

 
    def go(self):
        print(f"{self.name} поехала со скоростью {self.speed} км/ч.")

    def stop(self):
        print(f"{self.name} остановилась.")

    def turn(self, direction):
        print(f"{self.name} повернула {direction}.")


    def show_speed(self):
        print(f"Текущая скорость {self.name}: {self.speed} км/ч")



class TownCar(Car):
    def show_speed(self):
        print(f"Текущая скорость {self.name}: {self.speed} км/ч")
        if self.speed > 60:
            print("Внимание! Превышение скорости для городского автомобиля!")


class SportCar(Car):
    pass 


class WorkCar(Car):
    def show_speed(self):
        print(f"Текущая скорость {self.name}: {self.speed} км/ч")
        if self.speed > 40:
            print("Внимание! Превышение скорости для рабочей машины!")


class PoliceCar(Car):
    def __init__(self, name, color, speed=0):
        super().__init__(name, color, speed, is_police=True)




car1 = TownCar("Toyota Camry", "Синий", speed=70)
car2 = SportCar("Ferrari", "Красный", speed=120)
car3 = WorkCar("Газель", "Белый", speed=50)
car4 = PoliceCar("Ford Explorer", "Черно-белый", speed=80)


car1.go()
car1.show_speed()
car1.turn("налево")
car1.stop()
print()

car2.go()
car2.show_speed()
car2.turn("направо")
car2.stop()
print()

car3.go()
car3.show_speed()
car3.stop()
print()

car4.go()
print(f"Это полицейская машина? {'Да' if car4.is_police else 'Нет'}")
car4.show_speed()
car4.stop()