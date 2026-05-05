import functools


def takes(*types):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            for item in [*args, *kwargs.values()]:
                if not any(isinstance(item, t) for t in types):
                    raise TypeError(f"Элемент {item} не соответствует типам {types}")

            return result

        return wrapper

    return decorator



@takes(list)
def append_this(li, elem):
    '''append_this docs'''
    return li + [elem]


try:
    print(append_this([1, 2], [3, 4]))
except TypeError as e:
    print(type(e))

#append_this
#append_this docs
#[1, 2, [3, 4]]