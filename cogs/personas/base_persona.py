import discord
from discord.ext import commands
import os

class BasePersona(commands.Cog):
    def __init__(self, bot, persona_name, avatar_url):
        self.bot = bot
        self.persona_name = persona_name
        self.avatar_url = avatar_url
        self.persona_manager = bot.get_cog('PersonaManager')
        self.context = {}

    @commands.Cog.listener()
    async def on_message(self, message):
        '''Respond to messages when the persona is mentioned.'''
        if message.author.bot:
            return  # Ignore messages from other bots

        # Check if the persona's name is in the channel name (case-insensitive)
        if self.persona_name.lower() in message.channel.name.lower():
            # Case-insensitive check for persona name in the message content
            if self.persona_name.lower() in message.content.lower():
                await self.proxy_message(message)
        else:
            print(f"{self.persona_name} not responding in this channel: {message.channel.name}")

    async def proxy_message(self, message):
        '''Send the message as the persona using a cached webhook.'''
        persona_manager = self.bot.get_cog('PersonaManager')
        webhook = await persona_manager.get_webhook(message.channel, self.persona_name)

        if webhook:
            content = message.content.replace(self.persona_name + ":", "").strip()

            try:
                await webhook.send(
                    content=content,
                    username=self.persona_name,
                    avatar_url=f"{self.avatar_url}",
                )
                #await message.delete()  # Optionally delete the original message
            except Exception as e:
                print(f"Error while sending message as {self.persona_name}: {e}")
