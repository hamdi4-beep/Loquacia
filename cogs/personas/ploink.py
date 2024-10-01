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
        avatar_url = os.getenv("AVATAR_URL", "default_avatar_url_here")
        super().__init__(bot, persona_name, avatar_url)

        # Define the vault path where the markdown files are stored
        vault_path = os.getenv("VAULT_PATH", "./Ploink")  # Use environment variable or default
        self.vault_manager = ObsidianVaultManager(vault_path)
        self.indexer = VaultIndexer(vault_manager=self.vault_manager)  # Assuming initialization needed

        # Message counter to track every 5th message
        self.message_counter = 0

    @commands.Cog.listener()
    async def on_message(self, message):
        '''Respond to every 5th message when the persona is mentioned.'''
        if message.author.bot:
            return  # Ignore messages from other bots

        # Check if the persona's name is in the channel name (case-insensitive)
        if self.persona_name.lower() in message.channel.name.lower():
            self.message_counter += 1

            # Only reply to every 5th message
            if self.message_counter % 5 == 0:
                with message.channel.typing():
                    # Run the pipeline
                    ploink_flow.run(message.content)
                    # Retrieve the message ID from the context
                    message_id = ploink_flow.context.message_id
                    print("Flow Complete")
                    # Retrieve the response and questions for this message_id using VaultIndexer
                    try:
                        print("Trying search")
                        response = self.vault_manager.read_from_folder('Response', message_id)
                        questions = self.vault_manager.read_from_folder('Questions', message_id)
                        # Send the retrieved response and questions to the channel
                        await message.reply(
                            f"Ploink!\nMessage ID: {message_id}\nResponse: {response}\nQuestions: {questions}")
                    except (KeyError, ValueError) as e:
                        await message.reply(f"Error retrieving response or questions: {e}")
                    except Exception as e:
                        print_traceback(e)
            else:
                print(f"{self.persona_name} is not responding this time (message {self.message_counter})")

        else:
            print(f"{self.persona_name} not responding in this channel: {message.channel.name}")


async def setup(bot):
    await bot.add_cog(Ploink(bot))
