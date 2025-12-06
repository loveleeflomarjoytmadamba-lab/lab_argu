# Part 1 — Basic Function Arguments (with input)
def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type} and its name is {pet_name}.")

print("\n--- Part 1: Describe Pets ---")
for i in range(3):
    a_type = input(f"Enter animal type #{i+1}: ")
    p_name = input(f"Enter pet name #{i+1}: ")
    describe_pet(a_type, p_name)


# Part 2 — Positional vs Keyword Arguments
print("\n--- Part 2: Positional vs Keyword Arguments ---")

pos_animal = input("Positional → Enter animal: ")
pos_name = input("Positional → Enter pet name: ")
describe_pet(pos_animal, pos_name)

key_animal = input("Keyword → Enter animal: ")
key_name = input("Keyword → Enter pet name: ")
describe_pet(pet_name=key_name, animal_type=key_animal)


# Part 3 — Default Arguments
def describe_pet_default(pet_name, animal_type="dog"):
    print(f"I have a {animal_type} and its name is {pet_name}.")

print("\n--- Part 3: Default Arguments ---")

name1 = input("Enter a pet name (default animal = dog): ")
describe_pet_default(name1)

name2 = input("Enter another pet name: ")
animal2 = input("Enter the animal type: ")
describe_pet_default(name2, animal2)


# Part 4 — Create Your Own Function
def order_drink(drink, size="medium", iced=False):
    if iced:
        return f"Your order: {size} iced {drink}"
    else:
        return f"Your order: {size} hot {drink}"

print("\n--- Part 4: Order a Drink ---")

drink1 = input("Enter drink name (default size medium, default no ice): ")
print(order_drink(drink1))

drink2 = input("Enter drink name: ")
size2 = input("Enter size: ")
print(order_drink(drink2, size=size2))

drink3 = input("Enter drink name: ")
size3 = input("Enter size: ")
iced3 = input("Iced? (yes/no): ").lower() == "yes"
print(order_drink(drink3, size=size3, iced=iced3))


# Part 5 — Mini Calculator
def compute(operation, num1, num2=1):
    if operation == "add":
        return num1 + num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "subtract":
        return num1 - num2
    else:
        return "Invalid operation"

print("\n--- Part 5: Mini Calculator ---")

op = input("Enter operation (add/multiply/subtract): ")
n1 = float(input("Enter first number: "))

use_default = input("Use default second number? (yes/no): ")

if use_default.lower() == "yes":
    print("Result:", compute(op, n1))
else:
    n2 = float(input("Enter second number: "))
    print("Result:", compute(op, n1, n2))