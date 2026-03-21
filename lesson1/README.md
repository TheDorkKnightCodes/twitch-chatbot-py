# User Input & Variables

## What You'll Learn Today
- How to get input from the user with `input()`
- What variables are and how to use them
- How to combine variables with text using f-strings

---

## Variables: Storing Data

A **variable** is like a labeled box where you can store data. You "assign" a value to a variable using the `=` sign.

```python
name = "Alice"        # Text (called a "string")
age = 25              # A whole number (called an "integer")
height = 5.9          # A decimal number (called a "float")
is_student = True     # True or False (called a "boolean")
```

You can name variables almost anything, but they:
- Can't start with a number (`1name` is invalid)
- Can't have spaces (use `_` instead: `first_name`)
- Are case-sensitive (`Name` and `name` are different)

---

## Getting User Input

The `input()` function pauses your program and waits for the user to type something and press Enter.

```python
word = input("Type a word: ")
```

When this runs:
1. The program displays "Type a word: "
2. User types something and presses Enter
3. Whatever they typed gets stored in the `word` variable

---

## Combining Text with Variables (f-strings)

To include a variable inside text, use an **f-string** (formatted string):

```python
word = "hello"
print(f"The user typed {word}!")
# Output: The user typed hello
```

The `f` before the quotes tells Python to look inside `{}` for variables to insert.

---

## Your Task

Write a program that:
1. Asks the user to input their name
2. Stores their name in a variable
3. Prints "Hello <their_name>" using an f-string

**Example output:**
```
What is your name? Sam
Hello Sam
```

---

## Running Your Code

```bash
python lesson1_exercise.py
```
