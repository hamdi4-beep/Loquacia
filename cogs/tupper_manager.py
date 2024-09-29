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
