from lib.mistral import Persona


class FriendlyPersona(Persona):
    """
    A friendly persona that handles messages in a casual, conversational tone.
    """

    def prepare_message(self, message: str) -> dict:
        return {
            "model": "open-mistral-7b",
            "messages": [
                {"role": "system", "content": "You are a friendly assistant."},
                {"role": "user", "content": message}
            ],
            "temperature": 0.7
        }