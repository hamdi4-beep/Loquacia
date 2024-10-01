from discord.ext import commands
from lib.mistral import MistralAPIClient
from lib.pipeline.pipeline_implementation import PipelineContext
from lib.utils import print_traceback
from .base_persona import BasePersona
from lib.personas import DooiranPersona


class Dooiran(BasePersona):
    def __init__(self, bot):
        self.bot = bot
        persona_name = "Dooiran"
        avatar_url = "https://media.discordapp.net/attachments/1286569533405921300/1290169289902657648/84ad260c-551a-4210-8359-a4ae6f51bf94.webp?ex=66fb7b48&is=66fa29c8&hm=a1375e71c508db5d59126019e86a347dab830d3e24282e2476393eed65991ebd&=&animated=true&width=558&height=558"
        super().__init__(bot, persona_name, avatar_url)
        self.persona = DooiranPersona()

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author == self.bot.user:
            return
        if "the-bot-talks" in message.channel.name.lower():
            print(message.content)
            try:
                mistral_client = MistralAPIClient()
                context = PipelineContext()
                context.message = message.content
                response = mistral_client.send_message(self.persona, context=context)
            except Exception as e:
                print_traceback(e)
            await message.reply(f'{response}')

async def setup(bot):
    await bot.add_cog(Dooiran(bot))