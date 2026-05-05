import functools

def strip_range(start, end, char="."):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            values = list(func(*args, **kwargs))
            in_char = list(len(values[start:end]) * char)
            start_values = values[:start]
            end_values = values[end:]
            answer = start_values + in_char + end_values

            return "".join(answer)

        return wrapper
    return decorator


@strip_range(3, 5)
def beegeek():
    return 'beegeek'


print(beegeek())