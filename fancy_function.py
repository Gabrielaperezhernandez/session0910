def add_numbers(a, b, c=0):
    return a + b + c

print(add_numbers(1, 2))
print(add_numbers(5, 8))
#the function is returning but I am printing the results, if no the function will not print anything
print(add_numbers(5, 8, 9)) # call by POSITION. here c is taken as 9 because you have specified but if not specified like above, c will be taken as 0 as written in def of add_numbers
print(add_numbers(b = 7, c = 11, a = -100)) # call by NAME

#a function that calls itself is called recursive!
# factorial of n = n X factorial of n-1

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)
print(factorial(5))
print(factorial(10))

# functions can call other functions
# the name is bond, james bond
def greeting(name):
    return f"The name is: {name}"

def bond_name(first, last):
    return f"{last}, {first} {last}"

print(greeting("Sanchez, Maria Sanchez"))
print(greeting(bond_name("Jerry", "Bond")))

# functions can call other functions
# the name is bond, james bond
def greeting(name):
    message =  f"The name is: {name}\n"
    message += f"je m'appelle : le{name}"
    return message

def bond_name(first, last):
    return f"{last}, {first} {last}"

print(greeting("Sanchez, Maria Sanchez"))
print(greeting(bond_name("Jerry", "Bond")))