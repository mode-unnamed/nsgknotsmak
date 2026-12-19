from functools import wraps
def make_bold(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return f'<b>{result}</b>'
    return wrapper
@make_bold
def get_text():
    return 'hello world'
print(get_text())