<<<<<<< HEAD
# Calculator-py
My calc source code 
=======
def add(x: float, y: float) -> float:
    return x + y

def subtract(x: float, y: float) -> float:
    return x - y

def multiplication(x: float, y: float) -> float:
    return x * y

def divide(x: float, y: float) -> float:
    return x / y

print("Select operator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter choice (1/2/3/4):")

num1 = float(input("Enter first number"))
num2 = float(input("Enter second number"))

if choice == '1':
    print("Result:", add(num1, num2))
elif choice == '2':
    print("Result:", subtract(num1, num2))
elif choice == '3':
    print("Result:", multiplication(num1, num2))
elif choice == '4':
    print("Result:", divide(num1, num2)) 
>>>>>>> bd577b867de5c66460ea82b924e6c1972d80c3e3
