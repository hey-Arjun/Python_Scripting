# Cache return values
# Implement a decorator  that catches a return value of a function , so that when it called with same argument , the cached value is returned instead of re-executing the function
import time

def cache(func):
    cache_value = {}
    print(cache_value)
    def wrapper(*args):
        if args in cache_value:
            return cache_value[args]
        result = func(*args)
        cache_value[args] = result
        return result
    return wrapper

@cache
def longrun_func(a,b):
    time.sleep(4)
    return a + b

print(longrun_func(2,3))
print(longrun_func(2,3))
print(longrun_func(9,3))
