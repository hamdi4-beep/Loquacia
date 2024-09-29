
from .base_persona import BasePersona

class Bob(BasePersona):
    def __init__(self, bot):
        persona_name = "Bob"
        avatar_url = "https://cdn.discordapp.com/attachments/1286569533405921300/1290089391208792166/2c23f8b8-8848-42ba-a3da-6f0230f89057.webp?ex=66fb30df&is=66f9df5f&hm=c970f4bd9450c84cf9ade8f92bb4012ea300ede902871157ef5e6b1116fe8297&"
        super().__init__(bot, persona_name, avatar_url)

async def setup(bot):
    await bot.add_cog(Bob(bot))
