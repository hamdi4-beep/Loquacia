import discord
from discord.ext import commands
import json
import asyncio

from lib.utils import change_to_project_root

# Load configuration from config.json
with open('config/config.json') as f:
    config = json.load(f)

with open('config/token.json') as f:
    token = json.load(f)['discord']

# Enable all intents
intents = discord.Intents.all()

# Create the bot instance
bot = commands.AutoShardedBot(command_prefix=config['prefix'], intents=intents)

# List of initial cogs
initial_extensions = ['cogs.persona_manager']

# Async function to load extensions
async def load_extensions():
    for extension in initial_extensions:
        try:
            await bot.load_extension(extension)  # Await to properly load extensions
            print(f'Loaded extension: {extension}')
        except Exception as e:
            print(f'Failed to load extension {extension}: {e}')

# Event to confirm bot is connected
@bot.event
async def on_ready():
    print(f'{bot.user} is now connected!')

# Main async function
async def main():
    # Load the extensions (cogs)
    await load_extensions()

    # Start the bot
    await bot.start(token)

# Run the bot if this is the main module
if __name__ == "__main__":
    change_to_project_root()
    asyncio.run(main())
