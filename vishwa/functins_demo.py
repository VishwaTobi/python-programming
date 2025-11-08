def greet():
    print("Welcome to Python function!")

greet()
greet()
greet()

def greet_user(name):
    print("Hello, ", name)

greet_user("Ramesh")
greet_user("Raj")
greet_user("Salen")

def square(num):
    return num*num

result = square(6)
print("square:", result)

result = square(6)
print("square:", result)
print(square(10))
print(square(100))

def get_max(a,b):
    if a>b:
        return a
    else:
        return b

max_value = get_max(40,30)
print("Maximum:", max_value)

def greet_user(name):
    print("Hello, ", name + "!")

name = ["Alice", "Bob", "Charlie"]
for name in name:
greet_user(name)

greet_default()
greet_default("Ravi")