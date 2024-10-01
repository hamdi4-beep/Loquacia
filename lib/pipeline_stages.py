from lib.mistral import MistralAPIClient, Persona
from lib.pipeline_implementation import PipelineContext, ObsidianVaultManager, PipelineStage


class ContextAssessmentStage(PipelineStage):
    name = 'Context Assessment'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic content using the persona
        response = self.api_client.send_message(self.persona, context.data)
        print(response)
        context_assessment = response

        # Add the result to the context data dictionary
        context.data['context_assessment'] = context_assessment

        # Write the generated content to the vault
        vault_manager.write_to_folder(self.name, context.message_id, context_assessment)
        print(f"Context assessed for message ID {context.message_id}")
        return context


class PraiseStage(PipelineStage):
    name = 'Praise'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic praise using the persona
        response = self.api_client.send_message(self.persona, context.data)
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
        response = self.api_client.send_message(self.persona, context.data)
        response_output = response

        # Add the response output to the context data dictionary
        context.data['response'] = response_output

        # Write the generated response to the vault
        vault_manager.write_to_folder(self.name, context.message_id, response_output)
        print(f"Generated response for message ID {context.message_id}")
        return context


class WhatIDidWrongStage(PipelineStage):
    name = 'What I Did Wrong'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic reflections using the persona
        response = self.api_client.send_message(self.persona, context.data)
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
        response = self.api_client.send_message(self.persona, context.data)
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
        response = self.api_client.send_message(self.persona, context.data)
        context_loss_warnings = response

        # Add the context loss warnings to the context data dictionary
        context.data['context_loss_warnings'] = context_loss_warnings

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
        response = self.api_client.send_message(self.persona, context.data)
        reasoning_toc = response

        # Add the reasoning TOC output to the context data dictionary
        context.data['reasoning_toc'] = reasoning_toc

        # Write the generated reasoning to the vault
        vault_manager.write_to_folder(self.name, context.message_id, reasoning_toc)
        print(f"Reasoning TOC generated for message ID {context.message_id}")
        return context


