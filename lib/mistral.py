import requests
import json
from abc import ABC, abstractmethod

with open('config/token.json') as f:
    token = json.load(f)['discord']

class MistralAPIClient:
    """
    A class for interacting with the Mistral API.
    """

    api_key = token

    def __init__(self):
        self.base_url = "https://api.mistral.ai/v1"

    def send_message(self, persona, message: str) -> dict:
        """
        Sends a message to the Mistral API using the persona's specific message structure.
        """
        url = f"{self.base_url}/chat"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = persona.prepare_message(message)

        response = requests.post(url, headers=headers, json=payload)

        if response.status_code != 200:
            raise Exception(f"Failed to send message: {response.status_code}, {response.text}")

        return response.json()


class Persona(ABC):
    """
    Abstract base class for a Persona.
    Every persona will have its own way of handling messages.
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def prepare_message(self, message: str) -> dict:
        """
        Prepare the message to be sent to the Mistral API.
        This must be implemented by each persona.
        """
        pass


