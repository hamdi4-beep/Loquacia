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
