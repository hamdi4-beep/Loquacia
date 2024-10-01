import os

from lib.pipeline.pipeline_context import PipelineContext


class PipelineStage:
    """Base class for all pipeline stages."""

    def process(self, context: PipelineContext, vault_manager):
        """Processes the input context and returns the modified context."""
        raise NotImplementedError("Each stage must implement the process method.")

