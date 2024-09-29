import discord
from discord.ext import commands
import json
import os

# Load configuration from config.json
with open('config/config.json') as f:
    config = json.load(f)

intents = discord.Intents.default()
intents.message_content = True  # Enable message content intent

bot = commands.Bot(command_prefix=config['prefix'], intents=intents)

# Load cogs from the cogs folder
initial_extensions = ['cogs.tupper_manager', 'cogs.message_handler', 'cogs.database', 'cogs.events']

if __name__ == '__main__':
    for extension in initial_extensions:
        bot.load_extension(extension)

# Start the bot with the token from the config file
bot.run(config['token'])
