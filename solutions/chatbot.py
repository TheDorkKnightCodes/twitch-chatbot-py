import os
from twitchio.ext import commands
from datetime import datetime


class Bot(commands.Bot):

    def __init__(self):
        super().__init__(
            token=os.environ.get('TWITCH_TOKEN'),
            prefix='!',
            initial_channels=['your_channel']
        )

    async def event_ready(self):
        print(f'Logged in as | {self.nick}')

    async def event_message(self, message):
        # Ignore messages from the bot itself
        if message.echo:
            return

        print(f"[TWITCH] {message.author.name}: {message.content}")

        # ==========================================
        # Add your message handling below!
        # ==========================================

        # End with this line to allow the bot to still handle the commands below
        await self.handle_commands(message)

    # ==========================================
    # Add your commands below!
    # ==========================================

    @commands.command()
    async def hello(self, ctx: commands.Context):
        await ctx.send(f'Hello {ctx.author.name}!')

    @commands.command()
    async def time(self, ctx: commands.Context):
        from datetime import datetime
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        await ctx.send(f'The current time for the streamer is {current_time}!')

    @commands.command()
    async def rizz(self, ctx: commands.Context):
        import random
        rizz = random.randint(0, 100)
        await ctx.send(f'{ctx.author.name} has {rizz}% rizz')


bot = Bot()
bot.run()
