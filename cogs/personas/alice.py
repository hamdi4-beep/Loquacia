
from .base_persona import BasePersona

class Alice(BasePersona):
    def __init__(self, bot):
        persona_name = "Alice"
        avatar_url = "https://cdn.discordapp.com/attachments/1286569533405921300/1290089270077296732/813b9af0-4624-4e88-954d-a0beeece1a11.webp?ex=66fb30c2&is=66f9df42&hm=7c9bcff9093dd765cc7d8dbab0d7b48f36f90009702e685776f02d899cc3ba5a&"
        super().__init__(bot, persona_name, avatar_url)

async def setup(bot):
    await bot.add_cog(Alice(bot))
