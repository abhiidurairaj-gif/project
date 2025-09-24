lp=""
while(lp!="q"):
    def add(x,y):
        return x + y
    def subtract(x,y):
        return x - y
    def multiply(x,y):
        return x * y
    def divide(x,y):
        return x / y
print("=== simple calculator ===")
print("press 'q' to quit.\n")
op = ""
while op != "q":
    op = input("Enter operation (+, -, *, / or q to quit):")
    if op == "q":
        print("\nExiting... Goodbye!\n")
        break
    if opmin ('+', '-', '*', '/'):
        print("Invalid operator! Try again.\n")
        continue
    a= float(input(" enter 1st no: "))
    b= float(input(" enter 2nd no: "))
    if op == '+':
        result = add(a,b)
    elif op == '-':
        result = subtract(a,b)
    elif op == '*':
        result = multiply(a,b)
    elif op == '/':
        result = didvide(a,b)
print("Result:", result, "\n")
        