import os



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
        with open(file_path, 'w') as file:
            file.write(content)
        print(f"Written to {file_path}")

    def read_from_folder(self, stage_name, message_id):
        """Reads content from a stage-specific folder in the vault using the message ID."""
        file_path = os.path.join(self.vault_path, stage_name, f'{message_id}.md')
        if os.path.exists(file_path):
            with open(file_path, 'r') as file:
                content = file.read()
            print(f"Read from {file_path}")
            return content
        else:
            raise FileNotFoundError(f"File for message ID {message_id} in {stage_name} does not exist.")

class PipelineContext:
    """Holds metadata, including message ID, and acts as a key-value store between stages."""
    def __init__(self, data=None, message_id=None):
        self.data = data
        self.message_id = message_id
        self.metadata = {}

class PipelineManager:
    """Manages the execution of pipeline stages based on message ID."""

    def __init__(self, vault_manager: ObsidianVaultManager):
        self.stages = []
        self.vault_manager = vault_manager

    def add_stage(self, stage):
        """Add a new stage to the pipeline."""
        self.stages.append(stage)

    def run(self, context: PipelineContext):
        """Execute all stages in the pipeline, passing the message ID."""
        for stage in self.stages:
            try:
                print(f"Running stage: {stage.name}")
                stage.process(context, self.vault_manager)
            except Exception as e:
                print(f"Error in stage {stage.name}: {str(e)}")
                break

class PipelineStage:
    """Base class for all pipeline stages."""

    def __init__(self, name):
        self.name = name

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        """Processes the input context and returns the modified context."""
        raise NotImplementedError("Each stage must implement the process method.")

