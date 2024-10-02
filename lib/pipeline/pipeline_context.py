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
        self.user_message_history = []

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

    def add_user_message(self, message):
        """Add user message to the history, keeping only the last 5 messages."""
        self.user_message_history.append(message)
        if len(self.user_message_history) > 5:
            self.user_message_history.pop(0)

    def get_user_message_history(self):
        """Return the last 5 user messages."""
        return self.user_message_history
