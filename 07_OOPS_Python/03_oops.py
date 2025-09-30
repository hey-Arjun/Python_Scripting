# Inheritence
# create a electric car class that inherits from the car class has an additional attribute battry_size

class Car: 
    def __init__(self, brand , model):
        self.brand = brand
        self.model = model

    def full_name(self):
        return f"{self.brand} {self.model}"

class ElectricalCar(Car):
    def __init__(self, brand, model, battry_size):
        super().__init__(brand, model)
        self.battry_size = battry_size

my_tesla  =ElectricalCar("Tesla", "Model S", "85 KWh")
print(my_tesla.full_name())