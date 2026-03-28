# Write your code below this line

# Your goal: Build a simple calculator with a menu
while True:
    try:
        op1 = float(input("Enter first operand: "))
        break
    except ValueError:
        print("Enter a valid number!")

while True:
    try:
        op2 = float(input("Enter second operand: "))
        break
    except ValueError:
        print("Enter a valid number!")

op = ''
while op not in ['+', '-', '*', '/']:
    op = input("Enter a valid operator (+ OR - OR * OR /)").strip()

match op:
    case '+':
        ans = op1 + op2
    case '-':
        ans = op1 - op2
    case '*':
        ans = op1 * op2
    case '/':
        try:
            ans = op1 / op2
        except ZeroDivisionError:
            print("You are trying to divide by zero bruh")
            ans = float("NaN")
    case _:
        print("Huh?")

if ans == ans:
    print(f"Result: {ans}")
