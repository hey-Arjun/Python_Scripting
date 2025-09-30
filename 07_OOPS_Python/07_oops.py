# Static Method
# Add a static method to the car class that returns a general description of a car
# These are like Decorators
class Car: 
    total_car = 0

    def __init__(self, brand , model):
        self.__brand = brand
        self.model = model
        Car.total_car += 1

    def get_brand(self):
        return self.__brand

    def full_name(self):
        return f"{self.__brand} {self.model}"
    
    def fuel_type(self):
        return " Petrol or Diesel"
    
    @staticmethod
    def general_description():
        return "Cars are good for transeportation"

class ElectricalCar(Car):
    def __init__(self, brand, model, battry_size):
        super().__init__(brand, model)
        self.battry_size = battry_size

    def fuel_type(self):
        return " Electric Charge"


ElectricalCar("Tesla", "Model S", "85 KWh")
Car("TATA", "Safari")
Car("TATA", "nexon")

print(Car.total_car)

my_car = Car("TATA", "Altroz")
print(my_car.general_description())