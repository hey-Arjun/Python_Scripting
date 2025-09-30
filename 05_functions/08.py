#  function with **kwargs
# wap that  accepts any no of keyword arguments andprint them in format
def print_kwargs(**kwargs):
    for key , value in kwargs.items():
        print(f"{key}:{value}")

print_kwargs(name = "Arjun", power = "Intelligence")