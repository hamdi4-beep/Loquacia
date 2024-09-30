from lib.message_manager import MessageManager
from lib.pipeline_implementation import ObsidianVaultManager
from lib.pipeline_stages import PipelineStage


class PloinkFlow:
    """Manages the entire pipeline system, orchestrating stages, input, and context management."""
    def __init__(self, vault_path, var_path):
        self.vault_manager = ObsidianVaultManager(vault_path)
        self.message_manager = MessageManager(var_path)
        self.stages = []

    def add_stage(self, stage: PipelineStage):
        """Add a new stage to the PloinkFlow pipeline."""
        self.stages.append(stage)

    def run(self, user_input):
        """Execute the pipeline from user input."""
        context = self.message_manager.create_message_context(user_input)
        print(f"Starting pipeline with message ID: {context.message_id}")
        for stage in self.stages:
            try:
                print(f"Running stage: {stage.name}")
                stage.process(context, self.vault_manager)
            except Exception as e:
                print(f"Error in stage {stage.name}: {str(e)}")
                break