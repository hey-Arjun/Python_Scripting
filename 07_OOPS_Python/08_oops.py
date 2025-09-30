# property of Decoraters
# Use a property decorator in the Car class to make the model attribute read-only 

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
    


ElectricalCar("Tesla", "Model S", "85 KWh")
Car("TATA", "Safari")
Car("TATA", "nexon")

# print(Car.total_car)

my_car = Car("TATA", "Altroz")
# my_car.model = "City"
print(my_car.model)