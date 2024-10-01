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

        time.sleep(random.randint(1, 10))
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


