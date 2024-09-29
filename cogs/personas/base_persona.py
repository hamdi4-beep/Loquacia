import discord
from discord.ext import commands
import os

class BasePersona(commands.Cog):
    def __init__(self, bot, persona_name, avatar_url):
        self.bot = bot
        self.persona_name = persona_name
        self.avatar_url = avatar_url
        self.persona_manager = bot.get_cog('PersonaManager')

    @commands.Cog.listener()
    async def on_message(self, message):
        '''Respond to messages when the persona is mentioned.'''
        if message.author.bot:
            return  # Ignore messages from other bots

        # Case-insensitive check for persona name in the message content
        if self.persona_name.lower() in message.content.lower():
            await self.proxy_message(message)

    async def proxy_message(self, message):
        '''Send the message as the persona using a cached webhook.'''
        persona_manager = self.bot.get_cog('PersonaManager')
        webhook = await persona_manager.get_webhook(message.channel, self.persona_name)

        if webhook:
            avatar_path = os.path.join('personas', self.avatar_url)
            content = message.content.replace(self.persona_name + ":", "").strip()

            try:
                await webhook.send(
                    content=content,
                    username=self.persona_name,
                    avatar_url=f"{self.avatar_url}",
                    #files=[discord.File(avatar_path)]
                )
                await message.delete()  # Optionally delete the original message
            except Exception as e:
                print(f"Error while sending message as {self.persona_name}: {e}")
