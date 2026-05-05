def takes_positive(func):
    def wrapper(*args, **kwargs):
        total = list(args) + list(kwargs.values())
        for i in total:
            if not isinstance(i, int):
                raise TypeError
        for i in total:
            if i <= 0:
                raise ValueError
        return func(*args, **kwargs)

    return wrapper


@takes_positive
def positive_sum(*args):
    return sum(args)


try:
    print(positive_sum(-1, 2, 3, 4.2))
except Exception as err:
    print(type(err))


#<class 'TypeError'>