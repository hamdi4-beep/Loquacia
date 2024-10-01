import discord
from discord.ext import commands
import os

from lib.utils import print_traceback


class PersonaManager(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.webhook_cache = {}  # Cache webhooks: {channel_id: {persona_name: webhook}}

    @commands.Cog.listener()
    async def on_ready(self):
        '''Load all persona cogs from the 'cogs/personas/' directory on bot startup.'''
        print("Bot is ready. Starting to load personas...")

        # Path to the personas directory
        personas_folder = os.path.join(os.path.dirname(__file__), 'personas')

        if not os.path.exists(personas_folder):
            print(f'Error: Personas folder not found at {personas_folder}')
            return

        # Iterate over persona files and load them
        for filename in os.listdir(personas_folder):
            if filename.endswith('.py') and filename != 'base_persona.py':
                cog_name = filename[:-3]  # Remove the '.py' extension
                try:
                    # Load the persona cog statically
                    await self.bot.load_extension(f'cogs.personas.{cog_name}')
                    print(f'Loaded persona: {cog_name}')
                except Exception as e:
                    print_traceback(e)
                    print(f'Failed to load persona {cog_name}')

    async def get_webhook(self, channel, persona_name):
        '''Get or create a webhook for the persona.'''
        channel_cache = self.webhook_cache.get(channel.id, {})

        # Use cached webhook if available
        if persona_name in channel_cache:
            return channel_cache[persona_name]

        try:
            webhook = await channel.create_webhook(name=persona_name)
            print(f"Created webhook for {persona_name} in channel {channel.id}")

            # Cache the webhook for future use
            if channel.id not in self.webhook_cache:
                self.webhook_cache[channel.id] = {}
            self.webhook_cache[channel.id][persona_name] = webhook
            return webhook
        except Exception as e:
            print(f"Failed to create webhook for {persona_name}: {e}")
            return None

async def setup(bot):
    await bot.add_cog(PersonaManager(bot))
