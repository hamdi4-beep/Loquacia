from discord.ext import commands
from lib.ploinker import ploink_flow
from .base_persona import BasePersona

class Ploink(BasePersona):
    def __init__(self, bot):
        persona_name = "Ploink"
        avatar_url = "https://media.discordapp.net/attachments/1286569533405921300/1290169289902657648/84ad260c-551a-4210-8359-a4ae6f51bf94.webp?ex=66fb7b48&is=66fa29c8&hm=a1375e71c508db5d59126019e86a347dab830d3e24282e2476393eed65991ebd&=&animated=true&width=558&height=558"
        super().__init__(bot, persona_name, avatar_url)

    @commands.Cog.listener()
    async def on_message(self, message):
        '''Respond to messages when the persona is mentioned.'''
        if message.author.bot:
            return  # Ignore messages from other bots

        ploink_flow.run(message.content)
        await message.reply("Ploink!")

async def setup(bot):
    await bot.add_cog(Ploink(bot))
