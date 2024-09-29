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
