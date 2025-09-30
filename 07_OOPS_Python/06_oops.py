# class variables
# Add a class Variable to Car that keeps track of the number of Cars created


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