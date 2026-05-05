import functools

def returns(datatype):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            values = func(*args, **kwargs)
            if isinstance(values, datatype):
                return values
            else:
                raise TypeError
        return wrapper
    return decorator


@returns(int)
def add(a, b):
    return a + b

print(add(10, 5))