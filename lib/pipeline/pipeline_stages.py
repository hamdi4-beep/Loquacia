from lib.mistral import MistralAPIClient, Persona
from lib.personas import QuestionsPersona
from lib.pipeline.pipeline_implementation import PipelineContext, PipelineStage
from lib.vault_manager import ObsidianVaultManager


class ContextAssessmentStage(PipelineStage):
    name = 'Context Assessment'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic content using the persona
        response = self.api_client.send_message(self.persona, context)
        print(response)
        context_assessment = response

        # Add the result to the context data dictionary
        context.data['context_assessment'] = context_assessment

        # Write the generated content to the vault
        vault_manager.write_to_folder(self.name, context.message_id, context_assessment)
        print(f"Context assessed for message ID {context.message_id}")
        return context

class ReasoningAboutHowToAskAGoodQuestionStage(PipelineStage):
    name = 'Reasoning About How to Ask a Good Question'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic content using the persona to reason about asking insightful questions
        response = self.api_client.send_message(self.persona, context)
        print(response)
        reasoning_output = response

        # Add the generated output to the context data dictionary
        context.data['insightful_questions'] = reasoning_output

        # Write the reasoning output to the vault
        vault_manager.write_to_folder(self.name, context.message_id, reasoning_output)
        print(f"Reasoning about how to ask a good question generated for message ID {context.message_id}")
        return context


class PraiseStage(PipelineStage):
    name = 'Praise'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic praise using the persona
        response = self.api_client.send_message(self.persona, context)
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
        response = self.api_client.send_message(self.persona, context)
        response_output = response

        # Add the response output to the context data dictionary
        context.data['response'] = response_output

        # Write the generated response to the vault
        vault_manager.write_to_folder(self.name, context.message_id, response_output)
        print(f"Generated response for message ID {context.message_id}")
        return context


class WhatIDidWrongStage(PipelineStage):
    name = 'What I Did Wrong Last Time'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic reflections using the persona
        response = self.api_client.send_message(self.persona, context)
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
        response = self.api_client.send_message(self.persona, context)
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
        response = self.api_client.send_message(self.persona, context)
        context_loss_warnings = response

        # Add the context loss warnings to the context data dictionary
        context.data['context_loss_warning'] = context_loss_warnings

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
        print("Context", context)
        response = self.api_client.send_message(self.persona, context)
        reasoning_toc = response

        # Add the reasoning TOC output to the context data dictionary
        context.data['toc_structure'] = reasoning_toc

        # Write the generated reasoning to the vault
        vault_manager.write_to_folder(self.name, context.message_id, reasoning_toc)
        print(f"Reasoning TOC generated for message ID {context.message_id}")
        return context

class QuestionsStage(PipelineStage):
    name = 'Questions'

    def __init__(self, api_client: MistralAPIClient, persona: QuestionsPersona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Generate dynamic questions using the persona
        response = self.api_client.send_message(self.persona, context)
        questions_output = response

        # Add the questions output to the context data dictionary
        context.data['questions'] = questions_output

        # Write the generated questions to the vault
        vault_manager.write_to_folder(self.name, context.message_id, questions_output)
        print(f"Generated questions for message ID {context.message_id}")
        return context

class JudgementStage(PipelineStage):
    name = 'Judgement'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Load all the relevant sections from the vault
        try:
            context_assessment = vault_manager.read_from_folder("Context Assessment", context.message_id)
            what_i_did_wrong = vault_manager.read_from_folder("What I Did Wrong Last Time", context.message_id)
            praise = vault_manager.read_from_folder("Praise", context.message_id)
            response = vault_manager.read_from_folder("Response", context.message_id)
            tags = vault_manager.read_from_folder("Tags", context.message_id)
            questions = vault_manager.read_from_folder("Questions", context.message_id)

            # Combine all the sections into a single context for evaluation
            combined_content = f"""
            Context Assessment: {context_assessment}
            What I Did Wrong: {what_i_did_wrong}
            Praise: {praise}
            Response: {response}
            Tags: {tags}
            Questions: {questions}
            """

            # Add combined content to context
            context.data['combined_content'] = combined_content

            # Send combined content to the Judgement persona for grading
            response = self.api_client.send_message(self.persona, context)
            grade = response.strip()

            # Store the grade in the context
            context.data['grade'] = grade

            # Write the grade to the vault
            vault_manager.write_to_folder(self.name, context.message_id, grade)

            print(f"Judgement completed with a grade of {grade} for message ID {context.message_id}")
        except Exception as e:
            print(f"Error in Judgement stage: {e}")
            raise

class InputLoggerStage(PipelineStage):
    name = 'Input Logger'

    def __init__(self, api_client: MistralAPIClient, persona: Persona):
        self.api_client = api_client
        self.persona = persona
        super().__init__()

    def process(self, context: PipelineContext, vault_manager: ObsidianVaultManager):
        # Use the persona to log the input to a file
        # Write the grade to the vault
        vault_manager.write_to_folder(self.name, context.message_id, context.message)
        print(f"Input logged for message ID {context.message_id}")
        return context

