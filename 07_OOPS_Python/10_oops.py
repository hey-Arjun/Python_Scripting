# Multiple Inheritence
# create two classes Battry and Engine , and let the ElectricCar class inherit from both , demonstrating multiple Inheritence


class Car: 
    total_car = 0

    def __init__(self, brand , model):
        self.__brand = brand
        self.__model = model
        Car.total_car += 1

    def get_brand(self):
        return self.__brand

    def full_name(self):
        return f"{self.__brand} {self.__model}"
    
    def fuel_type(self):
        return " Petrol or Diesel"
    
    @staticmethod
    def general_description():
        return "Cars are good for transeportation"
    
    @property
    def model(self):
        return self.__model

class ElectricalCar(Car):
    def __init__(self, brand, model, battry_size):
        super().__init__(brand, model)
        self.battry_size = battry_size

    def fuel_type(self):
        return " Electric Charge"
    



# print(isinstance(my_tesla,Car))
# print(isinstance(my_tesla,ElectricalCar))
# Car("TATA", "Safari")
# Car("TATA", "nexon")

# # print(Car.total_car)

# my_car = Car("TATA", "Altroz")
# # my_car.model = "City"
# print(my_car.model)

class Battery:
    def battery_info(self):
        return "This is Battery"
    
class Engine:
    def engine_info(self):
        return "This is Engine"
class ElectricCarTwo(Battery, Engine, Car):
    pass

my_new_tesla = ElectricCarTwo("Tesla", "Model S")
print(my_new_tesla.engine_info())
print(my_new_tesla.battery_info())