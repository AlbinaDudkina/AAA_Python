import sys
from datetime import datetime

original_write = sys.stdout.write


def my_write(string_text):
    if string_text == '\n':
        return original_write(string_text)
    return original_write(datetime.now().strftime('[%Y-%m-%d %H:%M:%S]: ')
                          + string_text)


sys.stdout.write = my_write
print('1, 2, 3')
sys.stdout.write = original_write


def timed_output(function):
    def wrapper(name):
        sys.stdout.write(datetime.now().strftime('[%Y-%m-%d %H:%M:%S]: '))
        function(name)
    return wrapper


@timed_output
def print_greeting(name):
    print(f'Hello, {name}!')


print_greeting('Nikita')


def redirect_output(filepath):
    def decorator(func):
        def wrapper(*args, **kwargs):
            original_stdout = sys.stdout
            with open(filepath, 'w') as file:
                sys.stdout = file
                result = func(*args, **kwargs)
                sys.stdout = original_stdout
            return result
        return wrapper
    return decorator


@redirect_output('./function_output.txt')
def calculate():
    for power in range(1, 5):
        for num in range(1, 20):
            print(num ** power, end=' ')
        print()


calculate()
