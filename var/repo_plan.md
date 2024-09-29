Project Directory Structure

bash

loquacia/
│
├── cogs/                    # Bot functionality organized into Cogs (feature modules)
│   ├── tupper_manager.py     # Cog for managing user personas (add, edit, remove)
│   ├── message_handler.py    # Cog for handling message proxying
│   ├── database.py           # Cog for database handling (store personas)
│   └── events.py             # Cog for Discord events (message edits, deletions)
│
├── config/                   # Configuration files for different environments
│   └── config.json           # Configuration file for bot (prefix, token, etc.)
│
├── data/                     # Persistent data (SQLite database or files)
│   └── tupper_data.db        # Database file storing user persona configurations
│
├── lib/                      # External libraries or modules (not included in pip)
│   └── some_custom_module.py # Placeholder for any additional custom utilities
│
├── var/                      # Logs and temporary files (e.g., session data)
│   ├── log/                  # Log files
│   │   └── loquacia.log      # Log file for the bot's activity
│   └── tmp/                  # Temporary files
│
├── bot.py                    # Main bot file to initialize and load Cogs
├── requirements.txt          # Python dependencies for the project
└── README.md                 # Project documentation

1. bot.py – Main Bot Initialization

python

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

2. cogs/tupper_manager.py – Persona Management Cog

python

from discord.ext import commands

class TupperManager(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command()
    async def add_tupper(self, ctx, name: str, brackets: str, avatar_url: str):
        """Add a new persona (tupper) for the user."""
        user_id = ctx.author.id
        await self.bot.get_cog('Database').add_tupper(user_id, name, brackets, avatar_url)
        await ctx.send(f"Persona `{name}` has been added!")

    @commands.command()
    async def remove_tupper(self, ctx, name: str):
        """Remove a persona."""
        user_id = ctx.author.id
        await self.bot.get_cog('Database').remove_tupper(user_id, name)
        await ctx.send(f"Persona `{name}` has been removed!")

    @commands.command()
    async def list_tuppers(self, ctx):
        """List all personas for the user."""
        user_id = ctx.author.id
        tuppers = await self.bot.get_cog('Database').get_tuppers(user_id)
        if not tuppers:
            await ctx.send("You have no personas.")
        else:
            await ctx.send(f"Your personas: {', '.join([t['name'] for t in tuppers])}")

async def setup(bot):
    await bot.add_cog(TupperManager(bot))

3. cogs/message_handler.py – Message Handling Cog

python

from discord.ext import commands

class MessageHandler(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return  # Ignore messages from bots
        
        user_id = message.author.id
        tuppers = await self.bot.get_cog('Database').get_tuppers(user_id)
        
        for tupper in tuppers:
            if message.content.startswith(tupper['brackets']):
                # Proxy the message as the tupper
                await self.proxy_message(message, tupper)
                break

    async def proxy_message(self, message, tupper):
        webhook = await message.channel.create_webhook(name=tupper['name'])
        await webhook.send(
            content=message.content[len(tupper['brackets']):], 
            username=tupper['name'], 
            avatar_url=tupper['avatar_url']
        )
        await webhook.delete()
        await message.delete()

async def setup(bot):
    await bot.add_cog(MessageHandler(bot))

4. cogs/database.py – Database Cog

python

from discord.ext import commands
import aiosqlite

class Database(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.bot.loop.create_task(self.initialize_db())

    async def initialize_db(self):
        async with aiosqlite.connect('data/tupper_data.db') as db:
            await db.execute('''CREATE TABLE IF NOT EXISTS tuppers (
                                user_id INTEGER, 
                                name TEXT, 
                                brackets TEXT, 
                                avatar_url TEXT)''')
            await db.commit()

    async def add_tupper(self, user_id, name, brackets, avatar_url):
        async with aiosqlite.connect('data/tupper_data.db') as db:
            await db.execute('INSERT INTO tuppers (user_id, name, brackets, avatar_url) VALUES (?, ?, ?, ?)',
                             (user_id, name, brackets, avatar_url))
            await db.commit()

    async def remove_tupper(self, user_id, name):
        async with aiosqlite.connect('data/tupper_data.db') as db:
            await db.execute('DELETE FROM tuppers WHERE user_id = ? AND name = ?', (user_id, name))
            await db.commit()

    async def get_tuppers(self, user_id):
        async with aiosqlite.connect('data/tupper_data.db') as db:
            cursor = await db.execute('SELECT name, brackets, avatar_url FROM tuppers WHERE user_id = ?', (user_id,))
            rows = await cursor.fetchall()
            return [{'name': row[0], 'brackets': row[1], 'avatar_url': row[2]} for row in rows]

async def setup(bot):
    await bot.add_cog(Database(bot))

5. cogs/events.py – Events Cog

python

from discord.ext import commands

class Events(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message_edit(self, before, after):
        # Handle edited messages (optional, for proxy updates)
        pass

    @commands.Cog.listener()
    async def on_message_delete(self, message):
        # Handle message deletions (optional, e.g., remove proxied messages)
        pass

async def setup(bot):
    await bot.add_cog(Events(bot))

6. config/config.json – Configuration File

json

{
    "token": "your-discord-bot-token",
    "prefix": "!",
    "logging": {
        "level": "INFO",
        "file": "var/log/loquacia.log"
    }
}

7. requirements.txt – Dependencies

makefile

discord.py==2.3.2
aiosqlite==0.17.0