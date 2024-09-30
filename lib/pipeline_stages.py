from lib.pipeline_implementation import PipelineContext, ObsidianVaultManager, PipelineStage


class ContextAssessmentStage(PipelineStage):
    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Context assessment logic with message ID
        vault_manager.write_to_folder(self.name, context.message_id, "Context assessed.")
        print(f"Context assessed for message ID {context.message_id}")
        return context

class PraiseStage(PipelineStage):
    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Praise logic, pulling from Context Assessment and What I Did Wrong using message ID
        context_assessment = vault_manager.read_from_folder('ContextAssessmentStage', context.message_id)
        what_i_did_wrong = vault_manager.read_from_folder('WhatIDidWrongStage', context.message_id)
        praise_output = f"Praise based on: {context_assessment} and {what_i_did_wrong}"
        vault_manager.write_to_folder(self.name, context.message_id, praise_output)
        print(f"Generated praise for message ID {context.message_id}")
        return context

class ResponseStage(PipelineStage):
    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Response logic, pulling from Context Assessment and Reasoning About TOC using message ID
        context_assessment = vault_manager.read_from_folder('ContextAssessmentStage', context.message_id)
        reasoning_toc = vault_manager.read_from_folder('ReasoningTOCStage', context.message_id)
        response_output = f"Response built on: {context_assessment} and {reasoning_toc}"
        vault_manager.write_to_folder(self.name, context.message_id, response_output)
        print(f"Generated response for message ID {context.message_id}")
        return context

class WhatIDidWrongStage(PipelineStage):
    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # What I Did Wrong logic, enhanced by Context Assessment
        context_assessment = vault_manager.read_from_folder('ContextAssessmentStage', context.message_id)
        reflection_output = f"Reflections based on: {context_assessment}"
        vault_manager.write_to_folder(self.name, context.message_id, reflection_output)
        print(f"Generated reflection for message ID {context.message_id}")
        return context

class TagsStage(PipelineStage):
    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Tags logic, enhanced by Context Loss Warnings and What I Did Wrong
        context_loss_warnings = vault_manager.read_from_folder('ContextLossWarningsStage', context.message_id)
        what_i_did_wrong = vault_manager.read_from_folder('WhatIDidWrongStage', context.message_id)
        tags_output = f"Tags generated based on: {context_loss_warnings} and {what_i_did_wrong}"
        vault_manager.write_to_folder(self.name, context.message_id, tags_output)
        print(f"Generated tags for message ID {context.message_id}")
        return context

class ContextLossWarningsStage(PipelineStage):
    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Context Loss Warnings logic
        vault_manager.write_to_folder(self.name, context.message_id, "Context loss warnings generated.")
        print(f"Context loss warnings generated for message ID {context.message_id}")
        return context

class ReasoningTOCStage(PipelineStage):
    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Reasoning about the Table of Contents logic with message ID
        vault_manager.write_to_folder(self.name, context.message_id, "Reasoning TOC generated.")
        print(f"Reasoning TOC generated for message ID {context.message_id}")
        return context
