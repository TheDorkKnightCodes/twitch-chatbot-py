# Building a Simple Calculator

## What You'll Learn Today
- How to convert text to numbers with `int()` and `float()`
- Arithmetic operators: `+`, `-`, `*`, `/`
- How to make decisions with `if`/`elif`/`else` and `match`/`case`
- How to repeat code with loops
- How to handle errors gracefully

---

## Type Conversion

Remember how `input()` always returns text (a string)? Even if the user types `42`, it's stored as `"42"`, not the number `42`.

To use it as a number, convert it:

```python
age_text = input("How old are you? ")   # Returns "25"
age = int(age_text)                     # Converts to 25

price = float(input("Enter price: "))   # Converts directly to decimal
```

---

## Arithmetic Operators

| Operator | Meaning | Example |
|----------|---------|---------|
| `+` | Addition | `5 + 3` → `8` |
| `-` | Subtraction | `5 - 3` → `2` |
| `*` | Multiplication | `5 * 3` → `15` |
| `/` | Division | `6 / 3` → `2.0` |

---

## Making Decisions: Conditionals

Use `if` to check a condition and run code based on it:

```python
choice = input("Pick a number: ")

if choice == "1":
    print("You picked one!")
elif choice == "2":
    print("You picked two!")
else:
    print("Unknown choice!")
```

**Syntax reminder:**
- Conditions end with `:`
- Code blocks are indented (4 spaces)
- `==` checks equality, `=` assigns a value

---

## The `match` Statement: Python's Switch/Case

Python 3.10+ has a `match` statement, which works like a switch/case in other languages:

```python
choice = input("Pick a number: ")

match choice:
    case "1":
        print("You picked one!")
    case "2":
        print("You picked two!")
    case _:
        print("Unknown choice!")
```

The `_` is a wildcard that matches anything (like `else`).

**Note:** `match`/`case` requires Python 3.10 or later. Check with:
```bash
python --version
```

---

## Repeating Code: Loops

Sometimes you want to run the same code multiple times. That's what loops are for.

### The `while` Loop

Repeats code *while* a condition is true:

```python
count = 0
while count < 3:
    print(f"Count is {count}")
    count = count + 1  # Don't forget to update the variable!
```

This prints 0, 1, 2, then stops when count reaches 3.

### The `for` Loop

Iterates over a sequence (like a list or range):

```python
for i in range(5):
    print(i)  # Prints 0, 1, 2, 3, 4
```

### Breaking Out of Loops

Use `break` to exit a loop early, or `continue` to skip to the next iteration:

```python
while True:  # This would run forever...
    answer = input("Type 'skip' to go to next iteration, 'quit' to exit: ")
    if answer == "skip":
        continue # To next iteration, skips the print statement below
    elif answer == "quit":
        break  # Exit the loop
    print("You didn't say quit!")
```

---

## Error Handling: `try`/`except`

What happens if the user types "hello" when asked for a number? Your program crashes with a `ValueError`. Use `try`/`except` to handle this:

```python
try:
    number = int(input("Enter a number: "))
    print(f"You entered {number}")
except ValueError:
    print("That's not a valid number!")
```

How it works:
1. `try`: Attempt this code
2. `except`: If an error occurs, run this instead of crashing
3. `finally`: Run this code at the end, regardless of whether there was an error or not

Handle multiple error types:

```python
try:
    result = num1 / num2
except ValueError:
    print("Please enter valid numbers!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
```

### Combining Loops and Error Handling

A common pattern is to keep asking until valid input is received:

```python
while True:
    try:
        age = int(input("Enter your age: "))
        break  # Exit loop if conversion succeeded
    except ValueError:
        print("Invalid input. Please enter a number.")

print(f"You are {age} years old.")
```

---

## Your Task

Build a calculator with a menu. The program should:

1. Display a menu:
```
Calculator
-----------
1. Add
2. Subtract
3. Multiply
4. Divide
```

2. Ask the user to pick an operation

3. Ask for two numbers (handle invalid input gracefully!)

4. Display the result

**Example output:**
```
Calculator
-----------
1. Add
2. Subtract
3. Multiply
4. Divide

Pick an operation (1-4): 1
Enter first number: 10
Enter second number: 5
Result: 15
```

**Remember:** Handle errors! If the user types "abc" instead of a number, don't crash - tell them what went wrong.

---

## Bonus Challenge

After completing the basic version, try this:

Instead of a numbered menu, let the user type the operator directly:
```
Enter operator (+, -, *, /): +
Enter first number: 10
Enter second number: 5
Result: 15
```

**Hint:** Try using `match`/`case` with the operator!

---

## Running Your Code

```bash
python lesson2_exercise.py
```
