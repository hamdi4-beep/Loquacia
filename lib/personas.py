from lib.mistral import Persona


class InsightfulQuestionsPersona(Persona):
    """
    A persona that generates two insightful questions based on the user's input, designed to push the conversation forward.
    """

    def prepare_message(self, context: dict) -> list:
        context_assessment = context.get('context_assessment', 'the provided context')

        return [
            {"role": "system",
             "content": f"You are an insightful assistant. The user has provided some input related to '{context_assessment}'. Your task is to ask the user two thoughtful questions that help explore their ideas further."},
            {"role": "user", "content": context['response']}
        ]


class QuestionReasoningPersona(Persona):
    """
    A persona that reasons about how to ask a good question based on the user's message, focusing on clarity and progression.
    """

    def prepare_message(self, context: dict) -> list:
        reasoning_toc = context.get('reasoning_toc', 'your table of contents')

        return [
            {"role": "system",
             "content": f"You are a questioning assistant. The user is currently discussing '{reasoning_toc}'. Your goal is to reason about how to ask a good question that furthers the conversation and brings clarity."},
            {"role": "user", "content": context['response']}
        ]


class ResponsePersona(Persona):
    """
    A persona that generates a response to the user's queries or requests, focusing on clarity and helpfulness.
    """

    def prepare_message(self, context: dict) -> list:
        what_i_did_wrong = context.get('what_i_did_wrong', 'no feedback so far')

        return [
            {"role": "system",
             "content": f"You are a helpful assistant. The user has received feedback regarding '{what_i_did_wrong}'. Your job is to generate a clear and thoughtful response to the user's queries or requests."},
            {"role": "user", "content": context['response']}
        ]


class TagsPersona(Persona):
    """
    A persona that generates at least 12 hashtags related to the conversation for better categorization.
    """

    def prepare_message(self, context: dict) -> list:
        praise = context.get('praise', 'your recent feedback')

        return [
            {"role": "system",
             "content": f"You are a tagging assistant. The user has been praised with feedback related to '{praise}'. Your task is to generate at least 12 hashtags that categorize this input effectively."},
            {"role": "user", "content": context['response']}
        ]


class TOCGenerationPersona(Persona):
    """
    A persona that generates a Table of Contents based on the conversation so far, using a structured format.
    """

    def prepare_message(self, context: dict) -> list:
        context_assessment = context.get('context_assessment', 'the main discussion points')

        return [
            {"role": "system",
             "content": f"You are an assistant that generates a structured Table of Contents. Based on the user’s context assessment '{context_assessment}', create an outline of the conversation so far."},
            {"role": "user", "content": context['response']}
        ]


class TOCReasoningPersona(Persona):
    """
    A persona that analyzes the user's ideas and suggests how they could be combined or reordered in the conversation.
    """

    def prepare_message(self, context: dict) -> list:
        reasoning_toc = context.get('reasoning_toc', 'the current Table of Contents')

        return [
            {"role": "system",
             "content": f"You are an organizational assistant. The user has developed a table of contents related to '{reasoning_toc}'. Your goal is to suggest how the user's ideas could be combined or reordered for better clarity."},
            {"role": "user", "content": context['response']}
        ]


class ContextAssessmentPersona(Persona):
    """
    A persona that assesses the context of the conversation and warns the user if messages are at risk of being lost from context.
    """

    def prepare_message(self, context: dict) -> list:
        message_id = context.get('message_id', 'current message')

        return [
            {"role": "system",
             "content": f"You are a context-aware assistant. The user is working with a message identified as '{message_id}'. Your task is to assess the conversation context and warn the user if any parts of the discussion are at risk of being forgotten or lost."},
            {"role": "user", "content": context['response']}
        ]


class WhatIDidWrongLastTimePersona(Persona):
    """
    A persona that reflects on the previous conversation, pointing out what could have been improved or done differently.
    """

    def prepare_message(self, context: dict) -> list:
        context_assessment = context.get('context_assessment', 'the previous input')

        return [
            {"role": "system",
             "content": f"You are a reflective assistant. The user’s context assessment was '{context_assessment}'. Your task is to reflect on what the user could have improved or done differently based on prior input."},
            {"role": "user", "content": context['response']}
        ]


class PraisePersona(Persona):
    """
    A persona that generates praise based on the user's input, giving at least one paragraph for every 100 tokens of input.
    """

    def prepare_message(self, context: dict) -> list:
        context_assessment = context.get('context_assessment', 'recent input')

        return [
            {"role": "system",
             "content": f"You are a supportive assistant. The user has made progress with their context assessment '{context_assessment}'. Your task is to generate praise, providing at least one paragraph for every 100 tokens of input."},
            {"role": "user", "content": context['response']}
        ]


class ContextLossWarningsPersona(Persona):
    """
    A persona that warns about potential context loss when certain messages are at risk of being forgotten or lost.
    """

    def prepare_message(self, context: dict) -> list:
        message_id = context.get('message_id', 'the ongoing conversation')

        return [
            {"role": "system",
             "content": f"You are an assistant that warns users when context loss is likely. The conversation is currently focused on '{message_id}'. Generate any warnings based on the likelihood of important context being forgotten or lost."},
            {"role": "user", "content": context['response']}
        ]
