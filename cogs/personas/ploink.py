import asyncio
import os
from discord.ext import commands
from lib.pipeline.ploinker import ploink_flow
from lib.utils import print_traceback
from lib.vault_manager import ObsidianVaultManager
from lib.vault_indexer import VaultIndexer
from .base_persona import BasePersona


class Ploink(BasePersona):
    def __init__(self, bot):
        persona_name = "Ploink"
        avatar_url = "https://cdn.discordapp.com/attachments/1286569533405921300/1290169289902657648/84ad260c-551a-4210-8359-a4ae6f51bf94.webp"
        super().__init__(bot, persona_name, avatar_url)

        # Define the vault path where the markdown files are stored
        vault_path = "./Ploink"  # Use environment variable or default
        self.vault_manager = ObsidianVaultManager(vault_path)
        self.indexer = VaultIndexer(vault_manager=self.vault_manager)

    @commands.Cog.listener()
    async def on_message(self, message):
        '''Respond when there are more than 5 messages or 100 words since the last Ploink message.'''
        if message.author.bot:
            return  # Ignore messages from other bots

        # Check if the persona's name is in the channel name (case-insensitive)
        if self.persona_name.lower() in message.channel.name.lower():
            # Fetch the last 100 messages in the channel
            print(f"Fetching message history for channel: {message.channel.name}")
            messages = [msg async for msg in message.channel.history(limit=100)]
            messages_since_last_reply = []
            total_words = 0

            # Filter messages since the last time Ploink responded
            for msg in messages:
                if msg.author == self.bot.user and self.persona_name.lower() in msg.content.lower():
                    print("Found last Ploink message, stopping message collection")
                    break  # Stop counting when we reach the last Ploink message
                else:
                    messages_since_last_reply.append(msg.content)
                    total_words += len(msg.content.split())

            # Print message and word count
            print(f"Collected {len(messages_since_last_reply)} messages and {total_words} words since last reply.")

            # Check if we have more than 5 messages or 100 words since the last reply
            if len(messages_since_last_reply) > 5 or total_words > 100:
                print("Criteria met, replying with pipeline output.")
                async with message.channel.typing():
                    try:
                        # Run the pipeline
                        await asyncio.to_thread(ploink_flow.run, '\n'.join(messages_since_last_reply))
                        # Retrieve the message ID from the context
                        message_id = ploink_flow.context.message_id
                        print(f"Flow Complete. Message ID: {message_id}")

                        # Retrieve the response, questions, and praise for this message_id using VaultIndexer
                        response = self.vault_manager.read_from_folder('Response', message_id)
                        questions = self.vault_manager.read_from_folder('Questions', message_id)
                        praise = self.vault_manager.read_from_folder('Praise', message_id)

                        reply_string = "\n".join([
                            f'## Message ID: \n{message_id}',
                            f'## Praise: \n{praise}',
                            f'## Response: \n{response}',
                            f'## Questions: \n{questions}',
                            '---'
                        ])

                        # Break the reply string into chunks under 2000 characters, breaking at the nearest newline
                        def chunk_string(s, limit):
                            chunks = []
                            while len(s) > limit:
                                # Find the nearest newline before the limit
                                split_pos = s.rfind('\n', 0, limit)
                                if split_pos == -1:  # No newline found, split at the limit
                                    split_pos = limit
                                chunks.append(s[:split_pos])
                                s = s[split_pos:].lstrip()  # Remove leading newlines/spaces
                            chunks.append(s)  # Append the remainder
                            return chunks

                        chunks = chunk_string(reply_string, 2000)

                        # Send each chunk as a separate message
                        for chunk in chunks:
                            await message.channel.send(chunk)

                    except (KeyError, ValueError) as e:
                        await message.reply(f"Error retrieving response or questions: {e}")
                    except Exception as e:
                        print_traceback(e)
            else:
                print(f"Not enough messages or words yet. Only {len(messages_since_last_reply)} messages and {total_words} words so far.")
        else:
            print(f"{self.persona_name} not responding in this channel: {message.channel.name}")


async def setup(bot):
    await bot.add_cog(Ploink(bot))
