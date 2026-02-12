# code a simple decorator from scratch, explaining each part.
# Step 1: Start with the wrapper function that takes *args and **kwargs.
#Step 2: Explain the role of the inner function (the wrapper).
# Step 3: Demonstrate how to use the @
# Step 4: Highlight the importance of @functools.wraps 
# by showing a function's metadata before and after being decorated without it.

def my_decorator (func):
    def wrapper(*args,**Kwargs)
        print("before calling the actual function")
        result = func(*args,**Kwargs) #call the original function
        print("after calling the actual function")
        return result
    return wrapper

@my_decorator
def greet(name):
    print("hello", name)
    
@my_decorator
def gm(name):
    print("Good morning", name)
greet("john")
gm("Ron")
    
