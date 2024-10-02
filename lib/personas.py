from abc import ABC, abstractmethod

from lib.pipeline.pipeline_context import PipelineContext
from lib.pipeline.context_io import handle_context_io


class Persona(ABC):
    """
    Abstract base class for a Persona.
    Every persona will have its own way of handling messages.
    """

    @abstractmethod
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        """
        Prepare the message to be sent to the API.
        This method should generate the persona-specific prompt and add it to the messages.
        """
        pass


class DooiranPersona(Persona):
    """
    A persona for Dooiran.
    This persona processes based on the data required by the 'Dooiran' stage.
    """

    @handle_context_io('Dooiran')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are Dooiran, enthusiastic and full of life."
        })
        return messages


class InsightfulQuestionsPersona(Persona):
    """
    A persona that generates insightful questions based on the input.
    """

    @handle_context_io('Insightful Questions')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are an assistant that asks insightful questions."
        })
        return messages


class PraisePersona(Persona):
    """
    A persona that generates praise based on the output of previous stages.
    """

    @handle_context_io('Praise')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are a supportive assistant, giving praise to the user."
        })
        return messages


class ResponsePersona(Persona):
    """
    A persona that generates a response to the user's input.
    """

    @handle_context_io('Response')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are a helpful assistant generating a response to the user."
        })
        return messages


class ContextLossWarningsPersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('Context Loss Warnings')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are a context-aware assistant, watching for potential loss of important context."
        })
        return messages

class ContextAssessmentPersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('Context Assessment')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You are a context-aware assistant, you assess the context of the conversation."
        })
        return messages

class WhatIDidWrongLastTimePersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('What I Did Wrong Last Time')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "Critique the performance of the conversation and reason about what you can do better"
        })
        return messages

class TagsPersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('Tags')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You generate tags, generate a list of at least 12 hashtags relevant to the conversation."
        })
        return messages

class ReasoningAboutHowToAskAGoodQuestionPersona(Persona):
    """
    A persona that generates insights on how to ask good questions.
    """

    @handle_context_io('Reasoning About How to Ask a Good Question')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "Reason about how to ask a good question about what the user said"
        })
        return messages

class JudgementPersona(Persona):
    """
    A persona that evaluates all the sections and provides a final 1-10 grade.
    """

    @handle_context_io('Judgement')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a system message asking the assistant to give a grade
        messages.insert(0, {
            "role": "system",
            "content": "You are an assistant evaluating the overall quality of the response. Please give it a grade from 1-10 based on the content."
        })
        return messages

class QuestionsPersona(Persona):
    """
    A persona that generates questions based on the input provided.
    """

    @handle_context_io('Questions')
    def prepare_message(self, context, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "Generate 2 intelligent and insightful questions based on the input and the context of this conversation"
        })
        return messages



class TOCReasoningPersona(Persona):
    """
    A persona that warns the user about potential context loss.
    """

    @handle_context_io('TOC Reasoning')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        # Add a persona-specific system message to the messages list
        messages.insert(0, {
            "role": "system",
            "content": "You reason about what should go in the table of contents, and what additions need to be made"
        })
        return messages

class InputLoggerPersona(Persona):
    """Persona that logs user input to a file."""

    @handle_context_io('Input Logger')
    def prepare_message(self, context: PipelineContext, messages: list) -> list:
        user_input = context.message
        with open('input_logs.txt', 'a') as log_file:
            log_file.write(f"{context.message_id}: {user_input}\n")
        return messages
