# Assignment 5 - decorator that prints the operation name, inputs and output
from functools import wraps


def output_decorator(operation):
    """Takes the operation name and returns the actual decorator."""
    def decorator(func):
        @wraps(func)  # keeps the original function's name and docstring
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)  # run the original function first

            # build a readable string of all the inputs
            parts = [str(a) for a in args]
            parts += [f"{k}={v}" for k, v in kwargs.items()]
            inputs = ", ".join(parts)

            print("##########################")
            print("#", operation)
            print("# input:", inputs)
            print("# output:", result)
            print("##########################")
            return result
        return wrapper
    return decorator


# Adds two numbers and shows the result in the given format
@output_decorator("Adding")
def add(a, b):
    return a + b


@output_decorator("Multiplying")
def multiply(a, b):
    return a * b


if __name__ == "__main__":
    add(4, 3)
    add(a=10, b=5)       # keyword arguments work too
    multiply(6, 7)
