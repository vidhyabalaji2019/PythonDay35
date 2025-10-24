# 1. Function that prints "Hello, User!"
def greet_user():
    print("Hello, User!")

greet_user()


# 2. Function that returns the sum of two numbers
def calculate_sum(a, b):
    return a + b

print("Sum:", calculate_sum(10, 20))


# 3. Function that checks if a number is positive
def check_positive(num):
    if num > 0:
        return "Positive"
    else:
        pass  # Does nothing if number is not positive

print("Check Positive (5):", check_positive(5))
print("Check Positive (-2):", check_positive(-2))


# 4. Function to find maximum of three numbers
def find_max(a, b, c):
    return max(a, b, c)

print("Max:", find_max(10, 25, 15))


# 5. Demonstrate global and local variables
count = 10  # Global variable

def modify_count():
    global count
    count += 5
    print("Inside function, count =", count)

modify_count()
print("Outside function, count =", count)


# 6. Local vs Global variable demonstration
def modify_variable():
    message = "Local Scope"
    print("Inside function:", message)

modify_variable()
try:
    print("Outside function:", message)
except NameError:
    print("Outside function: message is not accessible (local variable)")


# 7. Recursive factorial function
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial(5):", factorial(5))


# 8. Recursive Fibonacci function
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("Fibonacci(6):", fibonacci(6))  # 0,1,1,2,3,5,8 => 8 is 6th term


# 9. Function with *args to sum numbers
def sum_numbers(*args):
    return sum(args)

print("Sum of multiple numbers:", sum_numbers(10, 20, 30, 40))


# 10. Function with **kwargs to print student details
def print_student_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key.capitalize()}: {value}")

print("\nStudent Details:")
print_student_details(name="Alice", age=20, grade="A")


# 11. Function that accepts another function (lambda example)
def apply_operation(func, a, b):
    return func(a, b)

result = apply_operation(lambda x, y: x + y, 5, 10)
print("Lambda Operation Result:", result)


# 12. Outer and Inner function example
def outer_function():
    def inner():
        return "Hello from Inner Function"
    return inner()

print(outer_function())


# 13. Use map() to double elements in a list
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print("Doubled List:", doubled)
