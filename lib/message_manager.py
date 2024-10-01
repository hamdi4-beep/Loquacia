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