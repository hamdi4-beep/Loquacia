# Directory Structure and Python File Contents

## Directory: `.`

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\bot.py`

```python
import discord
from discord.ext import commands
import json
import asyncio

from lib.utils import change_to_project_root

# Load configuration from config.json
with open('config/config.json') as f:
    config = json.load(f)

with open('config/token.json') as f:
    token = json.load(f)['discord']

# Enable all intents
intents = discord.Intents.all()

# Create the bot instance
bot = commands.AutoShardedBot(command_prefix=config['prefix'], intents=intents)

# List of initial cogs
initial_extensions = ['cogs.persona_manager']

# Async function to load extensions
async def load_extensions():
    for extension in initial_extensions:
        try:
            await bot.load_extension(extension)  # Await to properly load extensions
            print(f'Loaded extension: {extension}')
        except Exception as e:
            print(f'Failed to load extension {extension}: {e}')

# Event to confirm bot is connected
@bot.event
async def on_ready():
    print(f'{bot.user} is now connected!')

# Main async function
async def main():
    # Load the extensions (cogs)
    await load_extensions()

    # Start the bot
    await bot.start(token)

# Run the bot if this is the main module
if __name__ == "__main__":
    change_to_project_root()
    asyncio.run(main())

```

## Directory: `cogs`

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\cogs\persona_manager.py`

```python
import discord
from discord.ext import commands
import os

from lib.utils import print_traceback


class PersonaManager(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.webhook_cache = {}  # Cache webhooks: {channel_id: {persona_name: webhook}}

    @commands.Cog.listener()
    async def on_ready(self):
        '''Load all persona cogs from the 'cogs/personas/' directory on bot startup.'''
        print("Bot is ready. Starting to load personas...")

        # Path to the personas directory
        personas_folder = os.path.join(os.path.dirname(__file__), 'personas')

        if not os.path.exists(personas_folder):
            print(f'Error: Personas folder not found at {personas_folder}')
            return

        # Iterate over persona files and load them
        for filename in os.listdir(personas_folder):
            if filename.endswith('.py') and filename != 'base_persona.py':
                cog_name = filename[:-3]  # Remove the '.py' extension
                try:
                    # Load the persona cog statically
                    await self.bot.load_extension(f'cogs.personas.{cog_name}')
                    print(f'Loaded persona: {cog_name}')
                except Exception as e:
                    print_traceback(e)
                    print(f'Failed to load persona {cog_name}')

    async def get_webhook(self, channel, persona_name):
        '''Get or create a webhook for the persona.'''
        channel_cache = self.webhook_cache.get(channel.id, {})

        # Use cached webhook if available
        if persona_name in channel_cache:
            return channel_cache[persona_name]

        try:
            webhook = await channel.create_webhook(name=persona_name)
            print(f"Created webhook for {persona_name} in channel {channel.id}")

            # Cache the webhook for future use
            if channel.id not in self.webhook_cache:
                self.webhook_cache[channel.id] = {}
            self.webhook_cache[channel.id][persona_name] = webhook
            return webhook
        except Exception as e:
            print(f"Failed to create webhook for {persona_name}: {e}")
            return None

async def setup(bot):
    await bot.add_cog(PersonaManager(bot))

```

## Directory: `cogs\personas`

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\cogs\personas\alice.py`

```python

from .base_persona import BasePersona

class Alice(BasePersona):
    def __init__(self, bot):
        persona_name = "Alice"
        avatar_url = "https://cdn.discordapp.com/attachments/1286569533405921300/1290089270077296732/813b9af0-4624-4e88-954d-a0beeece1a11.webp?ex=66fb30c2&is=66f9df42&hm=7c9bcff9093dd765cc7d8dbab0d7b48f36f90009702e685776f02d899cc3ba5a&"
        super().__init__(bot, persona_name, avatar_url)

async def setup(bot):
    await bot.add_cog(Alice(bot))

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\cogs\personas\base_persona.py`

```python
import discord
from discord.ext import commands
import os

class BasePersona(commands.Cog):
    def __init__(self, bot, persona_name, avatar_url):
        self.bot = bot
        self.persona_name = persona_name
        self.avatar_url = avatar_url
        self.persona_manager = bot.get_cog('PersonaManager')
        self.context = {}

    @commands.Cog.listener()
    async def on_message(self, message):
        '''Respond to messages when the persona is mentioned.'''
        if message.author.bot:
            return  # Ignore messages from other bots

        # Check if the persona's name is in the channel name (case-insensitive)
        if self.persona_name.lower() in message.channel.name.lower():
            # Case-insensitive check for persona name in the message content
            if self.persona_name.lower() in message.content.lower():
                await self.proxy_message(message)
        else:
            print(f"{self.persona_name} not responding in this channel: {message.channel.name}")

    async def proxy_message(self, message):
        '''Send the message as the persona using a cached webhook.'''
        persona_manager = self.bot.get_cog('PersonaManager')
        webhook = await persona_manager.get_webhook(message.channel, self.persona_name)

        if webhook:
            content = message.content.replace(self.persona_name + ":", "").strip()

            try:
                await webhook.send(
                    content=content,
                    username=self.persona_name,
                    avatar_url=f"{self.avatar_url}",
                )
                #await message.delete()  # Optionally delete the original message
            except Exception as e:
                print(f"Error while sending message as {self.persona_name}: {e}")

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\cogs\personas\bob.py`

```python

from .base_persona import BasePersona

class Bob(BasePersona):
    def __init__(self, bot):
        persona_name = "Bob"
        avatar_url = "https://cdn.discordapp.com/attachments/1286569533405921300/1290089391208792166/2c23f8b8-8848-42ba-a3da-6f0230f89057.webp?ex=66fb30df&is=66f9df5f&hm=c970f4bd9450c84cf9ade8f92bb4012ea300ede902871157ef5e6b1116fe8297&"
        super().__init__(bot, persona_name, avatar_url)

async def setup(bot):
    await bot.add_cog(Bob(bot))

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\cogs\personas\dooiran.py`

```python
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
```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\cogs\personas\ploink.py`

```python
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

```

## Directory: `lib`

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\message_manager.py`

```python
import json
import os
import random

from lib.pipeline.pipeline_implementation import PipelineContext


class MessageIDGenerator:
    """Generates a message ID in the format <adjective>-<color>-<animal>."""

    def __init__(self, var_path):
        self.var_path = var_path
        self.adjectives = self.load_json('adjectives.json')
        self.colors = self.load_json('colors.json')
        self.animals = self.load_json('animals.json')

    def load_json(self, filename):
        """Loads a JSON file containing a list of strings."""
        file_path = os.path.join(self.var_path, filename)
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                return json.load(f)
        else:
            raise FileNotFoundError(f"{file_path} does not exist.")

    def generate_message_id(self):
        """Generates a message ID using a random adjective, color, and animal."""
        adjective = random.choice(self.adjectives)
        color = random.choice(self.colors)
        animal = random.choice(self.animals)
        return f"{adjective}-{color}-{animal}"


class MessageManager:
    """Manages user input, assigns message IDs, and routes input through the pipeline."""

    def __init__(self, var_path):
        self.id_generator = MessageIDGenerator(var_path)  # Uses the MessageIDGenerator class

    def create_message_context(self, user_input):
        """Create a PipelineContext object from user input and assign a message ID."""
        message_id = self.id_generator.generate_message_id()
        context = PipelineContext(message=user_input, message_id=message_id)
        return context
```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\mistral.py`

```python
import asyncio
import random
import time

import json
from abc import ABC, abstractmethod
from mistralai import Mistral  # Importing the official Mistral library

from lib.pipeline.pipeline_implementation import PipelineContext
from lib.utils import change_to_project_root

change_to_project_root()
with open('config/token.json') as f:
    token = json.load(f)['mistral']

model = "mistral-large-latest"

# Initialize the Mistral client with the API key
client = Mistral(api_key=token)


class MistralAPIClient:
    """
    A class for interacting with the Mistral API using the official client.
    """

    def __init__(self):
        self.model = model
        self.client = client

    def send_message(self, persona, context: PipelineContext) -> dict:
        """
        Sends a message to the Mistral API using the persona's specific message structure.
        """
        # Get the prepared message structure from the Persona
        messages = persona.prepare_message(context)

        time.sleep(random.randint(1, 3))
        # Use the official Mistral client to send the message and get a response
        chat_response = self.client.chat.complete(
            model=self.model,
            messages=messages
        )

        # Return the generated response from the API
        return chat_response.choices[0].message.content

class Persona(ABC):
    """
    Abstract base class for a Persona.
    Every persona will have its own way of handling messages.
    """

    @abstractmethod
    def prepare_message(self, message: str) -> dict:
        """
        Prepare the message to be sent to the Mistral API.
        This must be implemented by each persona.
        """
        pass



```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\personas.py`

```python
from abc import ABC, abstractmethod

from lib.pipeline.pipeline_context import PipelineContext
from lib.pipeline.context_io import handle_context_io


class Persona(ABC):
    """
    Abstract base class for a Persona.
    Every persona will have its own way of handling messages.
    """

    @abstractmethod
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        """
        Prepare the message to be sent to the API.
        This method should generate the persona-specific prompt and add it to the messages.
        """
        pass


class DooiranPersona(Persona):
    """
    A persona for Dooiran.
    This persona processes based on the data required by the 'Dooiran' stage.
    """

    @handle_context_io('Dooiran')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are Dooiran, enthusiastic and full of life."
        })
        return messages


class InsightfulQuestionsPersona(Persona):
    """
    A persona that generates insightful questions based on the input.
    """

    @handle_context_io('Insightful Questions')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are an assistant that asks insightful questions."
        })
        return messages


class PraisePersona(Persona):
    """
    A persona that generates praise based on the output of previous stages.
    """

    @handle_context_io('Praise')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are a supportive assistant, giving praise to the user."
        })
        return messages


class ResponsePersona(Persona):
    """
    A persona that generates a response to the user's input.
    """

    @handle_context_io('Response')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are a helpful assistant generating a response to the user."
        })
        return messages


class ContextLossWarningsPersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('Context Loss Warnings')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are a context-aware assistant, watching for potential loss of important context."
        })
        return messages

class ContextAssessmentPersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('Context Assessment')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are a context-aware assistant, you assess the context of the conversation."
        })
        return messages

class WhatIDidWrongLastTimePersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('What I Did Wrong Last Time')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "Critique the performance of the conversation and reason about what you can do better"
        })
        return messages

class TagsPersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('Tags')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You generate tags, generate a list of at least 12 hashtags relevant to the conversation."
        })
        return messages

class ReasoningAboutHowToAskAGoodQuestionPersona(Persona):
    """
    A persona that generates insights on how to ask good questions.
    """

    @handle_context_io('Reasoning About How to Ask a Good Question')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "Reason about how to ask a good question about what the user said"
        })
        return messages

class JudgementPersona(Persona):
    """
    A persona that evaluates all the sections and provides a final 1-10 grade.
    """

    @handle_context_io('Judgement')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a system message asking the assistant to give a grade
        messages.insert(0, {
            "role": "system",
            "content": "You are an assistant evaluating the overall quality of the response. Please give it a grade from 1-10 based on the content."
        })
        return messages

class QuestionsPersona(Persona):
    """
    A persona that generates questions based on the input provided.
    """

    @handle_context_io('Questions')
    def prepare_message(self, context, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "Generate 2 intelligent and insightful questions based on the input and the context of this conversation"
        })
        return messages



class TOCReasoningPersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('TOC Reasoning')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You reason about what should go in the table of contents, and what additions need to be made"
        })
        return messages
```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\utils.py`

```python
import traceback


def change_to_project_root():
    for i in range(6):
        if '.git' in os.listdir():
            break
        os.chdir('..')


def print_traceback(exc: Exception):
    # Get the full traceback as a string and print it
    traceback_str = ''.join(traceback.format_exception(type(exc), exc, exc.__traceback__))
    print(traceback_str)


import os


def write_directory_structure_to_markdown(root_dir, output_file):
    with open(output_file, 'w') as f:
        f.write(f"# Directory Structure and Python File Contents\n\n")

        for foldername, subfolders, filenames in os.walk(root_dir):
            # Ignore hidden directories (starting with '.')
            subfolders[:] = [d for d in subfolders if not d.startswith('.')]

            # Filter out any files that aren't Python files
            py_files = [file for file in filenames if file.endswith('.py')]

            # Only process directories that contain at least one .py file
            if py_files:
                folder_relative = os.path.relpath(foldername, root_dir)
                f.write(f"## Directory: `{folder_relative}`\n\n")

                for filename in py_files:
                    file_path = os.path.join(foldername, filename)
                    f.write(f"### File: `{file_path}`\n\n")
                    f.write(f"```python\n")
                    try:
                        with open(file_path, 'r') as py_file:
                            content = py_file.read()
                            f.write(content + '\n')
                    except Exception as e:
                        f.write(f"# Could not read file: {e}\n")
                    f.write(f"```\n\n")


if __name__ == "__main__":
    change_to_project_root()
    root_directory = os.getcwd()
    output_md_file = 'Ploink/directory_structure.md'

    write_directory_structure_to_markdown(root_directory, output_md_file)

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\vault_indexer.py`

```python
import os
import mmap
import json
from collections import defaultdict
import spacy

from lib.utils import change_to_project_root
from lib.vault_manager import ObsidianVaultManager

# Load the spaCy model for key term extraction
nlp = spacy.load("en_core_web_md")

class VaultIndexer:
    DEFAULT_MMAP_SIZE = 1024 * 1024 * 100  # Default size for mmap (100MB)
    CHECKPOINT_INTERVAL = 100  # Save to mmap after processing every 100 responses

    def __init__(self, vault_manager, index_file="inverted_index.dat", mmap_size=None):
        """
        Initialize the VaultIndexer with the vault path and set up memory-mapped file for indexing.

        Parameters:
        - vault_manager: Instance of ObsidianVaultManager to manage the vault interactions.
        - index_file: Path to the file that will store the memory-mapped index.
        - mmap_size: Size of the memory-mapped file (in bytes). If not provided, DEFAULT_MMAP_SIZE is used.
        """
        self.vault_manager = vault_manager
        self.index_file = index_file
        self.mmap_size = mmap_size or self.DEFAULT_MMAP_SIZE
        self.inverted_index = {
            'tags': defaultdict(set),     # Map tags to message IDs
            'terms': defaultdict(set),    # Map terms to message IDs
            'toc': defaultdict(set),      # Map ToC sections to message IDs
            'message_ids': {},            # Map message IDs to metadata (tags, terms, ToC)
        }
        self.mmap_obj = None

        try:
            self.load_inverted_index()  # Try loading from memory-mapped file
        except Exception as e:
            print("Error loading inverted index. Building a new one.")
            self.inverted_index = {
                'tags': defaultdict(set),
                'terms': defaultdict(set),
                'toc': defaultdict(set),
                'message_ids': {}
            }

    def create_mmap_file(self):
        """
        Create or open the memory-mapped file with the defined size.
        """
        if not os.path.exists(self.index_file):
            with open(self.index_file, 'wb') as f:
                f.write(b'\x00' * self.mmap_size)  # Initialize the file with empty bytes

        self.mmap_file = open(self.index_file, 'r+b')
        self.mmap_obj = mmap.mmap(self.mmap_file.fileno(), self.mmap_size)

    def extract_key_terms(self, text):
        """
        Extract key terms from a given text using spaCy.
        """
        doc = nlp(text)
        terms = [chunk.text for chunk in doc.noun_chunks if len(chunk.text) > 1]
        return terms

    def build_inverted_index(self):
        """
        Traverse the vault, index messages by message ID, tags, content terms, and ToC sections.
        """
        self.create_mmap_file()  # Set up memory-mapped file

        # Traverse the vault directory and process each file
        for toc_section_folder in os.listdir(self.vault_manager.vault_path):
            toc_section_path = os.path.join(self.vault_manager.vault_path, toc_section_folder)

            if os.path.isdir(toc_section_path):
                for message_file in os.listdir(toc_section_path):
                    if message_file.endswith(".md"):
                        message_id = message_file.replace(".md", "")
                        content = self.vault_manager.read_from_folder(toc_section_folder, message_id)
                        self.index_message(content, message_id, toc_section_folder)

        # Final save after building the entire index
        self.save_inverted_index()

    def index_message(self, content, message_id, toc_section):
        """
        Index a single message (Ploink message) from the vault.
        """
        # Extract tags and key terms
        tags = self.extract_tags(content)
        terms = self.extract_key_terms(content)

        # Map message_id to its metadata
        self.inverted_index['message_ids'][message_id] = {
            'content': content,
            'toc': toc_section,
            'tags': tags,
            'terms': terms
        }

        # Index tags by mapping them to message IDs
        for tag in tags:
            self.inverted_index['tags'][tag].add(message_id)  # Store message ID for each tag

        # Index key terms by mapping them to message IDs
        for term in terms:
            self.inverted_index['terms'][term].add(message_id)  # Store message ID for each term

        # Index ToC section by mapping it to message IDs
        self.inverted_index['toc'][toc_section].add(message_id)  # Store message ID for ToC section

    def extract_tags(self, content):
        """
        Extract tags from the message content.
        This function assumes tags are prefixed with '#' in the content (e.g., #YautjaCulture).
        """
        tags = [word for word in content.split() if word.startswith("#")]
        print(f"Extracted tags: {tags}")  # Debugging: print the extracted tags
        return tags

    def save_inverted_index(self):
        """
        Save the inverted index to the memory-mapped file as a JSON structure.
        """

        # Custom JSON encoder that converts sets to lists
        def set_default(obj):
            if isinstance(obj, set):
                return list(obj)
            raise TypeError

        # Use the custom encoder to serialize the inverted index, converting sets to lists
        index_data = json.dumps(self.inverted_index, default=set_default).encode('utf-8')

        # Ensure the index fits in the allocated memory-mapped file size
        if len(index_data) > self.mmap_size:
            raise ValueError("Index size exceeds the memory-mapped file size. Consider increasing the mmap size.")

        # Write the index data into the memory-mapped file
        self.mmap_obj.seek(0)
        self.mmap_obj.write(index_data)
        self.mmap_obj.flush()

    def load_inverted_index(self):
        """
        Load the inverted index from the memory-mapped file if it exists and restore it as defaultdict(set).
        """
        self.create_mmap_file()

        # Read from the memory-mapped file
        self.mmap_obj.seek(0)
        index_data = self.mmap_obj.read(self.mmap_size).decode('utf-8').strip('\x00')

        if index_data:
            loaded_index = json.loads(index_data)

            # Restore defaultdict(set) for 'tags', 'terms', and 'toc'
            self.inverted_index = defaultdict(set, loaded_index)

            # Convert lists back to sets for relevant keys
            for key in ['tags', 'terms', 'toc']:
                if key in self.inverted_index:
                    self.inverted_index[key] = defaultdict(set,
                                                           {k: set(v) for k, v in self.inverted_index[key].items()})
        else:
            print("Memory-mapped file is empty. No index to load.")

    def search(self, search_type, search_value):
        """
        Optimized search function using the inverted index structure with sets for fast lookups.
        """
        print(f"Performing search for type: '{search_type}' and value: '{search_value}'")

        if search_type not in self.inverted_index:
            raise ValueError(
                f"Invalid search type '{search_type}'. Must be one of: {list(self.inverted_index.keys())}.")

        # Directly return the set of message IDs for the search_value
        return list(self.inverted_index[search_type].get(search_value, set()))  # Convert to list for output

    def close_mmap(self):
        """
        Close the memory-mapped object and file to free up resources.
        """
        if self.mmap_obj:
            self.mmap_obj.close()
        if self.mmap_file:
            self.mmap_file.close()



if __name__ == "__main__":
    # Example Usage:
    change_to_project_root()
    # Define the vault path where the markdown files are stored
    vault_path = "./Ploink"  # Replace with the actual path to the Obsidian vault

    # Create an instance of ObsidianVaultManager to handle file reading
    vault_manager = ObsidianVaultManager(vault_path)

    # Create the VaultIndexer and pass the vault manager into it
    indexer = VaultIndexer(vault_manager, mmap_size=1024 * 1024 * 50)  # 50MB memory-mapped file size

    # Build the inverted index from the vault structure
    indexer.build_inverted_index()

    # Perform searches: Search by tags, message IDs, content terms, or ToC sections
    print("Search by Tag:", indexer.search('tags', "#YautjaCulture"))
    print("Search by Message ID:", indexer.search('message_ids', "cosmic-crimson-panther"))
    print("Search by Term:", indexer.search('terms', "gestation"))
    print("Search by ToC:", indexer.search('toc', "3.4 Hybrid offspring and societal expectations"))

    # Close the memory-mapped file after usage
    indexer.close_mmap()

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\vault_manager.py`

```python
import os
import chardet


class ObsidianVaultManager:
    """Manages the interaction with the Obsidian Vault (folders and files), with support for message IDs."""

    def __init__(self, vault_path):
        self.vault_path = vault_path
        if not os.path.exists(vault_path):
            os.makedirs(vault_path)

    def write_to_folder(self, stage_name, message_id, content):
        """Writes content to a stage-specific folder in the vault with a message ID."""
        stage_folder = os.path.join(self.vault_path, stage_name)
        if not os.path.exists(stage_folder):
            os.makedirs(stage_folder)

        file_path = os.path.join(stage_folder, f'{message_id}.md')
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Written to {file_path}")

    def read_from_folder(self, stage_name, message_id):
        """Reads content from a stage-specific folder in the vault using the message ID."""
        file_path = os.path.join(self.vault_path, stage_name, f'{message_id}.md')
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File for message ID {message_id} in {stage_name} does not exist.")

        return self.read_file(file_path)

    def read_file(self, file_path):
        """Reads a file with proper encoding detection using chardet."""
        with open(file_path, 'rb') as file:
            raw_data = file.read()  # Read the raw binary data
            result = chardet.detect(raw_data)  # Detect encoding
            encoding = result['encoding']  # Extract detected encoding

        print(f"Detected encoding for {file_path}: {encoding}")

        # Open the file using the detected encoding, handle errors by replacing problematic characters
        with open(file_path, 'r', encoding=encoding, errors='replace') as file:
            content = file.read()

        return content

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\__init__.py`

```python

```

## Directory: `lib\pipeline`

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\pipeline\context_io.py`

```python
from functools import wraps


def handle_context_io(stage_name):
    """
    Decorator to handle input/output management in the PipelineContext for personas.
    Adds a message for each key in the inputs with the format:
    ### Key
    value
    Also adds the user's message at the end.
    """

    def decorator(prepare_message_func):
        @wraps(prepare_message_func)
        def wrapper(self, context, *args, **kwargs):
            # Collect the input data from the context
            collected_data = context.collect_input_data(stage_name)

            # Build the assistant messages for each key in the input
            messages = []
            for key, value in collected_data.items():
                messages.append({
                    "role": "assistant",
                    "content": f"### {key}\n{value}"
                })

            # Add the user's message from the context
            messages.append({
                "role": "user",
                "content": context.message
            })

            # Call the original prepare_message function to let the persona customize additional messages if needed
            messages = prepare_message_func(self, context, messages, *args, **kwargs)

            # Store the generated messages in the context as output
            context.store_output(stage_name, messages)

            return messages

        return wrapper

    return decorator

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\pipeline\pipeline_context.py`

```python
class PipelineContext:
    """
    Holds metadata, including message ID, and acts as a key-value store between stages.
    The registry is included in the context to manage input/output dependencies between stages.
    """

    def __init__(self, message=None, message_id=None, registry=None):
        self.data = {}
        self.message_id = message_id
        self.registry = registry or {}
        self.metadata = {}
        self.message = message

    def __repr__(self):
        return str({
            'data': self.data,
            'message_id': self.message_id,
            'registry': self.registry,
            'metadata': self.metadata,
            'message': self.message
        })

    def get_required_inputs(self, stage_name: str):
        """
        Retrieve the required input keys for a given stage from the registry.
        """
        return self.registry.get(stage_name, {}).get('inputs', [])

    def get_output_key(self, stage_name: str):
        """
        Retrieve the output key for a given stage from the registry.
        Assumes each stage produces exactly one key as output.
        """
        outputs = self.registry.get(stage_name, {}).get('outputs', [])
        if outputs is None or len(outputs) < 1:
            return None
        return outputs[0]

    def collect_input_data(self, stage_name: str):
        """
        Collect the input data for a given stage from the context based on the registry.
        """
        required_inputs = self.get_required_inputs(stage_name)
        collected_data = {key: self.data.get(key) for key in required_inputs if key in self.data}

        # Ensure all required inputs are available
        if len(collected_data) != len(required_inputs):
            missing_keys = set(required_inputs) - set(collected_data.keys())
            raise ValueError(f"Missing required context keys for {stage_name}: {missing_keys}")

        return collected_data

    def store_output(self, stage_name: str, output_data):
        """
        Store the output data in the context using the output key for the stage.
        """
        output_key = self.get_output_key(stage_name)
        self.set_data(output_key, output_data)

    def set_data(self, key, value):
        """
        Set data in the context.
        """
        self.data[key] = value

    def get_data(self, key):
        """
        Retrieve data from the context.
        """
        return self.data.get(key)

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\pipeline\pipeline_implementation.py`

```python
import os

from lib.pipeline.pipeline_context import PipelineContext


class PipelineStage:
    """Base class for all pipeline stages."""

    def process(self, context: PipelineContext, vault_manager):
        """Processes the input context and returns the modified context."""
        raise NotImplementedError("Each stage must implement the process method.")


```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\pipeline\pipeline_stages.py`

```python
from lib.mistral import MistralAPIClient, Persona
from lib.personas import QuestionsPersona
from lib.pipeline.pipeline_implementation import PipelineContext, PipelineStage
from lib.vault_manager import ObsidianVaultManager


class ContextAssessmentStage(PipelineStage):
    name = 'Context Assessment'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic content using the persona
        response = self.api_client.send_message(self.persona, context)
        print(response)
        context_assessment = response

        # Add the result to the context data dictionary
        context.data['context_assessment'] = context_assessment

        # Write the generated content to the vault
        vault_manager.write_to_folder(self.name, context.message_id, context_assessment)
        print(f"Context assessed for message ID {context.message_id}")
        return context

class ReasoningAboutHowToAskAGoodQuestionStage(PipelineStage):
    name = 'Reasoning About How to Ask a Good Question'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic content using the persona to reason about asking insightful questions
        response = self.api_client.send_message(self.persona, context)
        print(response)
        reasoning_output = response

        # Add the generated output to the context data dictionary
        context.data['insightful_questions'] = reasoning_output

        # Write the reasoning output to the vault
        vault_manager.write_to_folder(self.name, context.message_id, reasoning_output)
        print(f"Reasoning about how to ask a good question generated for message ID {context.message_id}")
        return context


class PraiseStage(PipelineStage):
    name = 'Praise'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic praise using the persona
        response = self.api_client.send_message(self.persona, context)
        praise_output = response

        # Add the praise output to the context data dictionary
        context.data['praise'] = praise_output

        # Write the generated praise to the vault
        vault_manager.write_to_folder(self.name, context.message_id, praise_output)
        print(f"Generated praise for message ID {context.message_id}")
        return context


class ResponseStage(PipelineStage):
    name = 'Response'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic response using the persona
        response = self.api_client.send_message(self.persona, context)
        response_output = response

        # Add the response output to the context data dictionary
        context.data['response'] = response_output

        # Write the generated response to the vault
        vault_manager.write_to_folder(self.name, context.message_id, response_output)
        print(f"Generated response for message ID {context.message_id}")
        return context


class WhatIDidWrongStage(PipelineStage):
    name = 'What I Did Wrong Last Time'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic reflections using the persona
        response = self.api_client.send_message(self.persona, context)
        reflection_output = response

        # Add the reflection output to the context data dictionary
        context.data['what_i_did_wrong'] = reflection_output

        # Write the generated reflection to the vault
        vault_manager.write_to_folder(self.name, context.message_id, reflection_output)
        print(f"Generated reflection for message ID {context.message_id}")
        return context


class TagsStage(PipelineStage):
    name = 'Tags'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic tags using the persona
        response = self.api_client.send_message(self.persona, context)
        tags_output = response

        # Add the tags output to the context data dictionary
        context.data['tags'] = tags_output

        # Write the generated tags to the vault
        vault_manager.write_to_folder(self.name, context.message_id, tags_output)
        print(f"Generated tags for message ID {context.message_id}")
        return context


class ContextLossWarningsStage(PipelineStage):
    name = 'Context Loss Warnings'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic context loss warnings using the persona
        response = self.api_client.send_message(self.persona, context)
        context_loss_warnings = response

        # Add the context loss warnings to the context data dictionary
        context.data['context_loss_warning'] = context_loss_warnings

        # Write the generated context loss warnings to the vault
        vault_manager.write_to_folder(self.name, context.message_id, context_loss_warnings)
        print(f"Context loss warnings generated for message ID {context.message_id}")
        return context


class ReasoningTOCStage(PipelineStage):
    name = 'Reasoning About the Table of Contents'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic reasoning about the Table of Contents using the persona
        print("Context", context)
        response = self.api_client.send_message(self.persona, context)
        reasoning_toc = response

        # Add the reasoning TOC output to the context data dictionary
        context.data['toc_structure'] = reasoning_toc

        # Write the generated reasoning to the vault
        vault_manager.write_to_folder(self.name, context.message_id, reasoning_toc)
        print(f"Reasoning TOC generated for message ID {context.message_id}")
        return context

class QuestionsStage(PipelineStage):
    name = 'Questions'

    def __init__(self, api_client: MistralAPIClient, persona: QuestionsPersona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic questions using the persona
        response = self.api_client.send_message(self.persona, context)
        questions_output = response

        # Add the questions output to the context data dictionary
        context.data['questions'] = questions_output

        # Write the generated questions to the vault
        vault_manager.write_to_folder(self.name, context.message_id, questions_output)
        print(f"Generated questions for message ID {context.message_id}")
        return context

class JudgementStage(PipelineStage):
    name = 'Judgement'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Load all the relevant sections from the vault
        try:
            context_assessment = vault_manager.read_from_folder("Context Assessment", context.message_id)
            what_i_did_wrong = vault_manager.read_from_folder("What I Did Wrong Last Time", context.message_id)
            praise = vault_manager.read_from_folder("Praise", context.message_id)
            response = vault_manager.read_from_folder("Response", context.message_id)
            tags = vault_manager.read_from_folder("Tags", context.message_id)
            questions = vault_manager.read_from_folder("Questions", context.message_id)

            # Combine all the sections into a single context for evaluation
            combined_content = f"""
            Context Assessment: {context_assessment}
            What I Did Wrong: {what_i_did_wrong}
            Praise: {praise}
            Response: {response}
            Tags: {tags}
            Questions: {questions}
            """

            # Add combined content to context
            context.data['combined_content'] = combined_content

            # Send combined content to the Judgement persona for grading
            response = self.api_client.send_message(self.persona, context)
            grade = response.strip()

            # Store the grade in the context
            context.data['grade'] = grade

            # Write the grade to the vault
            vault_manager.write_to_folder(self.name, context.message_id, grade)

            print(f"Judgement completed with a grade of {grade} for message ID {context.message_id}")
        except Exception as e:
            print(f"Error in Judgement stage: {e}")
            raise

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\pipeline\ploinker.py`

```python
from lib.pipeline.ploink_flow import PloinkFactory
from lib.utils import change_to_project_root

# Ensure we are in the correct directory
change_to_project_root()

# Set up vault path and variable path for the wordlists
vault_path = "./Ploink"
var_path = "./var/wordlists"  # Path to the JSON files
dot_file_path = "./var/ploink_flow.dot"

# Initialize the factory with the DOT file
factory = PloinkFactory(dot_file_path, vault_path, var_path)

# Build the PloinkFlow object from the DOT file
ploink_flow = factory.build_pipeline()

if __name__ == '__main__':
    # Run the pipeline with user input
    user_input = input("Say Something:")
    ploink_flow.run(user_input)

```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\pipeline\ploink_flow.py`

```python
import json
import re

from lib.message_manager import MessageManager
from lib.personas import *  # import the personas used in the stages
from lib.pipeline.pipeline_stages import *
from lib.utils import print_traceback
from lib.vault_manager import ObsidianVaultManager


class PloinkFlow:
    """Manages the entire pipeline system, orchestrating stages, input, and context management."""

    def __init__(self, vault_path, var_path):
        self.vault_manager = ObsidianVaultManager(vault_path)
        self.message_manager = MessageManager(var_path)
        self.stages = {}
        self.edges = []
        self.executed_stages = set()  # New set to track executed stages

    def add_stage(self, stage_name, stage):
        """Add a new stage to the PloinkFlow pipeline."""
        self.stages[stage_name] = stage

    def add_edge(self, from_stage, to_stage, context_key):
        """Add an edge between two stages with a specific context key."""
        self.edges.append((from_stage, to_stage, context_key))

    def run(self, user_input):
        """Execute the pipeline based on the DOT graph structure."""
        self.context = self.message_manager.create_message_context(user_input)
        print(f"Starting pipeline with message ID: {self.context.message_id}")

        # Ensure we are iterating over the correct stages
        if not self.edges:
            print("No edges defined in the flow")
            return

        # Process stages in the order of edges (graph-based execution)
        for from_stage, to_stage, context_key in self.edges:
            print(f'from:{from_stage} to:{to_stage} key:{context_key}')
            try:
                # # Check if the stage has already been executed
                if from_stage in self.executed_stages:
                    print(f"Skipping already executed stage: {from_stage}")
                    continue

                stage = self.stages[from_stage]
                print(f"Running stage: {stage.name}, passing key: {context_key}")

                # Ensure the context contains the key being passed
                stage.process(self.context, self.vault_manager)

                # Mark this stage as executed
                self.executed_stages.add(from_stage)

            except Exception as e:
                print(f"Error in Ploink {stage.name}")
                print_traceback(e)
                continue  # Continue to the next stage even if an error occurs

        print(f"Pipeline completed with message ID: {self.context.message_id}")
        self.executed_stages = set()


class PloinkFactory:
    """Manages the creation of PloinkFlow based on a DOT file, and generates a registry of input dependencies."""

    def __init__(self, dot_file_path, vault_path, var_path):
        self.dot_file_path = dot_file_path
        self.vault_path = vault_path
        self.var_path = var_path
        self.registry_output_path = 'var/tmp/data_registry.json'
        self.stage_mapping = self._create_stage_mapping()
        self.dot_lines = self._read_dot_file()
        self.flow = PloinkFlow(vault_path, var_path)
        self.registry = {}

    def _read_dot_file(self):
        """Reads the DOT file into a list of lines."""
        with open(self.dot_file_path, "r") as file:
            return file.readlines()

    def _create_stage_mapping(self):
        """Create a mapping between stage names and their respective classes."""
        mistral_client = MistralAPIClient()
        return {
            'Context Assessment': ContextAssessmentStage(mistral_client, ContextAssessmentPersona()),
            'What I Did Wrong Last Time': WhatIDidWrongStage(mistral_client, WhatIDidWrongLastTimePersona()),
            'Praise': PraiseStage(mistral_client, PraisePersona()),
            'Response': ResponseStage(mistral_client, ResponsePersona()),
            'Tags': TagsStage(mistral_client, TagsPersona()),
            'Reasoning About the Table of Contents': ReasoningTOCStage(mistral_client, TOCReasoningPersona()),
            'Reasoning About How to Ask a Good Question': ReasoningAboutHowToAskAGoodQuestionStage(mistral_client,
                                                                                                   ReasoningAboutHowToAskAGoodQuestionPersona()),
            'Questions': QuestionsStage(mistral_client, QuestionsPersona()),  # Add QuestionsStage

        }

    def _parse_stages(self):
        """Parses the stages (nodes) from the DOT file and adds them to the pipeline."""
        print("Parsing Stages:")
        for line in self.dot_lines:
            # Only process lines that define stages (nodes)
            if '->' in line or '{' in line or '}' in line:
                continue

            try:
                # Extract the stage name from the line (anything in quotes before [)
                if '"' in line and '[' in line:
                    stage_name = line.split('"')[1].strip()
                    print(f"Adding stage: {stage_name}")  # Debugging print

                    # Ensure the stage is added to the flow and registry
                    if stage_name not in self.registry:
                        self.flow.add_stage(stage_name, self.stage_mapping.get(stage_name, None))
                        self.registry[stage_name] = {'inputs': [], 'outputs': []}
            except Exception as e:
                print(f"Failed to process stage: {line.strip()}, Error: {e}")

    import traceback

    def _parse_edges(self):
        """Parses the edges (relationships) from the DOT file, without using regex, and avoids duplication."""
        print("Parsing Edges (Manual Parsing):")

        for line in self.dot_lines:
            # Log each line before attempting to parse
            print(f"Processing line: {line.strip()}")

            # Only process lines that contain an edge (->)
            if "->" not in line:
                print(f"Skipping non-edge line: {line.strip()}")
                continue

            try:
                # Manually split the line by "->" and extract components
                parts = line.split("->")
                if len(parts) < 2:
                    print(f"Skipping invalid edge format: {line.strip()}")
                    continue

                from_stage = parts[0].strip().strip('"')  # Extract the 'from' stage
                to_stage_part = parts[1].strip()

                # Ensure that the second part contains both the 'to' stage and the label
                if "[" not in to_stage_part or "label=" not in to_stage_part:
                    print(f"Skipping invalid edge format: {line.strip()}")
                    continue

                # Split further to extract the 'to' stage and the label
                to_stage, label_part = to_stage_part.split("[", 1)
                to_stage = to_stage.strip().strip('"')  # Clean up the 'to' stage
                label_part = label_part.split("label=")[1].strip().strip('"').strip("];")

                # Fix trailing or leading whitespace/quotes in the label_part
                label_part = label_part.replace('"', '').strip()

                # Debugging print to see the extracted parts
                print(f"Adding edge from {from_stage} to {to_stage} with label {label_part}")

                # Add the edge to the flow
                self.flow.add_edge(from_stage, to_stage, label_part)

                # Avoid duplicating inputs or outputs
                if to_stage in self.registry and from_stage in self.registry:
                    if label_part not in self.registry[to_stage]['inputs']:
                        self.registry[to_stage]['inputs'].append(label_part)
                    if label_part not in self.registry[from_stage]['outputs']:
                        self.registry[from_stage]['outputs'].append(label_part)
                else:
                    print(f"Stage not found in registry: {from_stage} or {to_stage}")

            except Exception as e:
                print(f"Failed to process edge: {line.strip()}")
                # Use traceback to print the full error and stack trace
                print_traceback(e)

    def _write_registry_to_json(self):
        """Writes the generated registry to a JSON file."""
        with open(self.registry_output_path, 'w') as json_file:
            json.dump(self.registry, json_file, indent=4)
        print(f"Registry written to {self.registry_output_path}")

    def build_pipeline(self):
        """Builds the PloinkFlow object by parsing the DOT file and adding stages and edges."""
        self._parse_stages()  # Parse the stages (nodes)
        self._parse_edges()  # Parse the edges (relationships with context keys)
        self._write_registry_to_json()  # Write the registry to JSON
        return self.flow



```

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib\pipeline\__init__.py`

```python

```

## Directory: `lib_dorian`

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\lib_dorian\__init__.py`

```python

```

## Directory: `scripts`

### File: `C:\Users\total\Dropbox\Jordyn\code\Loquacia\scripts\__init__.py`

```python

```

