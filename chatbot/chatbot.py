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
        await self.handle_messages(message)

        if message.echo:
            return

        # ==========================================
        # Add your message handling below!
        # ==========================================

    # ==========================================
    # Add your commands below!
    # ==========================================

    @commands.command()
    async def hello(self, ctx: commands.Context):
        await ctx.send(f'Hello {ctx.author.name}!')


bot = Bot()
bot.run()
