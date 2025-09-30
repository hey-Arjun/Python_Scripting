# Encapsulation
# modify the car class to encapuate the brand attribute, making it private , and provide a getter method for it
# for making attributes private use ->   ex =  __brand
class Car: 
    def __init__(self, brand , model):
        self.__brand = brand
        self.model = model

    def get_brand(self):
        return self.__brand

    def full_name(self):
        return f"{self.__brand} {self.model}"

class ElectricalCar(Car):
    def __init__(self, brand, model, battry_size):
        super().__init__(brand, model)
        self.battry_size = battry_size


my_tesla  =ElectricalCar("Tesla", "Model S", "85 KWh")
print(my_tesla.get_brand())