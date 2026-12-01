import functools

def show_type(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"Тип результату: {type(result)}")
        return result
    return wrapper