# Building a Twitch Chatbot

## What You'll Learn Today
- How to structure code with functions
- How to work with libraries and environment variables
- How to respond to chat commands
- How to handle all messages (including privileged commands for admins)

---

## Functions: Reusable Code Blocks

Remember functions from earlier? They're even more powerful when you create your own:

```python
def greet(name):
    """This function greets the user by name."""
    print(f"Hello, {name}!")

greet("Alice")  # Prints: Hello, Alice!
greet("Bob")    # Prints: Hello, Bob!
```

**Key parts:**
- `def` keyword defines a function
- Parameters go inside `()`
- The docstring (`"""..."""`) describes what it does (optional but recommended)
- Code inside must be indented

### Functions That Return Values

Functions can also give back a result:

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # Prints: 8
```

---

## Working with Libraries

A **library** (or package) is code written by others that you can use in your projects. Python comes with many built-in libraries, and you can install more.

To use a library, you `import` it:

```python
import random

number = random.randint(1, 10)  # Picks a random number 1-10
print(number)
```

### Installing TwitchIO

Today we'll use **TwitchIO**, a library for building Twitch chatbots.
The starter code was tested with version 2.10.0 of the library so we will be using that specific version.

Install it with pip:
```bash
pip install twitchio==2.10.0
```

---

## Environment Variables: Keeping Secrets Safe

**Never hardcode secrets like tokens directly in your code!** Use environment variables instead.

In your terminal (or `.env` file), set:
```bash
export TWITCH_TOKEN="your_oauth_token_here"
```

Then in Python, read it with the `os` module:

```python
import os

token = os.environ.get('TWITCH_TOKEN')
if not token:
    print("Error: TWITCH_TOKEN not set!")
else:
    print(f"Token loaded")
```

**Best practice:** Always check if the variable exists before using it!

---

## The Starter Code

Here's the basic structure of our chatbot. **Don't worry about understanding everything yet** - we'll focus on the parts you need to modify.

```python
import os
from twitchio.ext import commands

class Bot(commands.Bot):

    def __init__(self):
        super().__init__(
            token=os.environ.get('TWITCH_TOKEN'),
            prefix='!',
            initial_channels=['your_channel']
        )

    async def event_ready(self):
        print(f'Logged in as | {self.nick}')

    @commands.command()
    async def hello(self, ctx: commands.Context):
        await ctx.send(f'Hello {ctx.author.name}!')

bot = Bot()
bot.run()
```

### Key Concepts:
- `Bot` is our main class that handles all Twitch connections
- `event_ready()` runs when the bot successfully connects
- `@commands.command()` is a **decorator** that marks a function as a chat command
- `ctx` (context) contains information about the message and who sent it
- `ctx.author.name` is the username of whoever typed the command
- `ctx.send()` sends a message back to chat

---

## Handling All Messages: `event_message()`

The `@commands.command()` decorator only catches messages that start with `!`. But what if you want to do something with *every* message?

Override `event_message()` to intercept all incoming messages:

```python
async def event_message(self, message):
        # Ignore messages from self
        if message.echo:
            return

        # Do something with the message e.g. just print it to terminal
        print(f"[{message.channel.name}] {message.author.name}: {message.content}")

        # Allow other commands defined with the decorator to run
        await self.handle_commands(message)
```

### Accessing Message Data

From a `message` object, you can get:
- `message.author.name` - Username who sent the message
- `message.content` - The full text of the message
- `message.channel.name` - The channel it was sent in

---

## Privileged Commands: Admin-Only Access

Want some commands to only work for you (the broadcaster)? Check if the sender is the channel owner:

```python
async def event_message(self, message):
    content = message.content.lower()
    author = message.author.name

    # Get the broadcaster name from the channel
    broadcaster = message.channel.name

    # Example: !say command that only works for the broadcaster
    if content.startswith('!say '):
        if author == broadcaster:
            text = message.content[5:]  # Remove "!say "
            await message.channel.send(text)
        else:
            await message.channel.send(f"Sorry @{author}, only the broadcaster can use that!")

    await self.handle_commands(message)
```

### How It Works:
1. We intercept *all* messages with `event_message()`
2. Check if the message starts with `!say `
3. Compare `author` to `broadcaster`
4. If it's the broadcaster, do the action; otherwise, send an error

---

## Your Task

The starter code handles the Twitch connection for you. Your job is to add commands!

### Command 1: `!hello`
When someone types `!hello`, the bot should reply with a greeting.

### Command 2: `!time`
When someone types `!time`, the bot should tell them the current local time.

**Hint:** Use Python's `datetime` module:
```python
from datetime import datetime
now = datetime.now()
current_time = now.strftime("%H:%M:%S")
```

### Command 3: Create a privileged command
Using `event_message()`, create a command that only the broadcaster can use. Ideas:
- `!say <message>` - Bot repeats a message (only broadcaster)

---

## Testing Your Bot

1. Set your token as an environment variable
2. Edit the `initial_channels` list in the code to include your channel
3. Run:
   ```bash
   python chatbot.py
   ```
4. Go to your Twitch chat and try your commands!

---

## Running Your Bot

```bash
python chatbot.py
```

---

## Ideas for More Commands

- `!discord` - Post a Discord link
- `!commands` - List all available commands
- `!slap <user>` - Playfully slap someone (with random responses)

## TwitchIO documentation

- [Homepage](https://twitchio.dev/en/latest/)
- [Events](https://twitchio.dev/en/latest/references/events/index.html)
