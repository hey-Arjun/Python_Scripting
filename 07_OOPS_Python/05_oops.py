#Polymorphism
#by defining a method fuel_type in both car and electricCar classes, but with different behaviours

class Car: 
    def __init__(self, brand , model):
        self.__brand = brand
        self.model = model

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


my_tesla  =ElectricalCar("Tesla", "Model S", "85 KWh")
print(my_tesla.fuel_type())

safari = Car("TATA", "Safari")
print(safari.fuel_type())