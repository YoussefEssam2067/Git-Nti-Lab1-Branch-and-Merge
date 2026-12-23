
# My First Python Program

def greet(name):
    print(f"Hello, {name}!")
    print("Welcome to Python programming.")

def calculate_sum(a, b):
    return a + b

# Main program
name = input("Enter your name: ")

greet(name)

num1 = 10
num2 = 20

result = calculate_sum(num1, num2)

print(f"The sum of {num1} + {num2} = {result}")
