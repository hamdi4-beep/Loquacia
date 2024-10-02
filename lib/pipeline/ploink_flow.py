import json
import re

from lib.message_manager import MessageManager
from lib.personas import *  # import the personas used in the stages
from lib.pipeline.pipeline_stages import *
from lib.utils import print_traceback
from lib.vault_manager import ObsidianVaultManager


import json
import re
from lib.message_manager import MessageManager
from lib.personas import *  # import the personas used in the stages
from lib.pipeline.pipeline_stages import *
from lib.utils import print_traceback
from lib.vault_manager import ObsidianVaultManager


class PloinkFlow:
    """Manages the entire pipeline system, orchestrating stages, input, and context management."""

    def __init__(self, vault_path, var_path):
        self.vault_manager = ObsidianVaultManager(vault_path)
        self.message_manager = MessageManager(var_path)
        self.stages = {}
        self.edges = []
        self.executed_stages = set()  # Track executed stages to avoid re-running
        self.stage_histories = {}  # Track last 5 outputs for each stage

    def add_stage(self, stage_name, stage):
        """Add a new stage to the PloinkFlow pipeline."""
        self.stages[stage_name] = stage
        self.stage_histories[stage_name] = []  # Initialize history for each stage

    def add_edge(self, from_stage, to_stage, context_key):
        """Add an edge between two stages with a specific context key."""
        self.edges.append((from_stage, to_stage, context_key))

    def run(self, user_input):
        """Execute the pipeline based on the DOT graph structure."""
        self.context = self.message_manager.create_message_context(user_input)
        self.context.flow = self  # Pass a reference to PloinkFlow so context can access histories
        self.context.add_user_message(user_input)  # Add user input to the message history
        print(f"Starting pipeline with message ID: {self.context.message_id}")

        if not self.edges:
            print("No edges defined in the flow")
            return

        # Process stages in the order defined by edges
        for from_stage, to_stage, context_key in self.edges:
            try:
                if from_stage in self.executed_stages:
                    print(f"Skipping already executed stage: {from_stage}")
                    continue

                stage = self.stages[from_stage]
                print(f"Running stage: {stage.name}, passing key: {context_key}")

                # Ensure the context contains the key being passed
                stage.process(self.context, self.vault_manager)

                # Store the output of the stage
                output = self.context.get_data(stage.name)
                if output:
                    self._update_stage_history(from_stage, output)

                self.executed_stages.add(from_stage)

            except Exception as e:
                print(f"Error in Ploink {stage.name}")
                print_traceback(e)
                continue

        print(f"Pipeline completed with message ID: {self.context.message_id}")
        self.executed_stages = set()  # Reset after execution

    def _update_stage_history(self, stage_name, output):
        """Keep the last 5 outputs for each stage."""
        history = self.stage_histories[stage_name]
        history.append(output)
        if len(history) > 5:
            history.pop(0)
        self.stage_histories[stage_name] = history

    def _get_stage_history(self, stage_name):
        """Retrieve the last 5 outputs for a given stage."""
        return self.stage_histories.get(stage_name, [])




class PloinkFactory:
    """Manages the creation of PloinkFlow based on a DOT file, and generates a registry of input dependencies."""

    def __init__(self, dot_file_path, vault_path, var_path):
        self.dot_file_path = dot_file_path
        self.vault_path = vault_path
        self.var_path = var_path
        self.registry_output_path = 'var/tmp/data_registry.json'
        self.stage_mapping = self._create_stage_mapping()
        self.dot_lines = self._read_dot_file()
        self.flow = PloinkFlow(vault_path, var_path)
        self.registry = {}

    def _read_dot_file(self):
        """Reads the DOT file into a list of lines."""
        with open(self.dot_file_path, "r") as file:
            return file.readlines()

    def _create_stage_mapping(self):
        """Create a mapping between stage names and their respective classes."""
        mistral_client = MistralAPIClient()
        return {
            'Context Assessment': ContextAssessmentStage(mistral_client, ContextAssessmentPersona()),
            'What I Did Wrong Last Time': WhatIDidWrongStage(mistral_client, WhatIDidWrongLastTimePersona()),
            'Praise': PraiseStage(mistral_client, PraisePersona()),
            'Response': ResponseStage(mistral_client, ResponsePersona()),
            'Tags': TagsStage(mistral_client, TagsPersona()),
            'Reasoning About the Table of Contents': ReasoningTOCStage(mistral_client, TOCReasoningPersona()),
            'Reasoning About How to Ask a Good Question': ReasoningAboutHowToAskAGoodQuestionStage(mistral_client,
                                                                                                   ReasoningAboutHowToAskAGoodQuestionPersona()),
            'Questions': QuestionsStage(mistral_client, QuestionsPersona()),  # Add QuestionsStage,
            'Input Logger': InputLoggerStage(mistral_client, InputLoggerPersona()),

        }

    def _parse_stages(self):
        """Parses the stages (nodes) from the DOT file and adds them to the pipeline."""
        print("Parsing Stages:")
        for line in self.dot_lines:
            # Only process lines that define stages (nodes)
            if '->' in line or '{' in line or '}' in line:
                continue

            try:
                # Extract the stage name from the line (anything in quotes before [)
                if '"' in line and '[' in line:
                    stage_name = line.split('"')[1].strip()
                    print(f"Adding stage: {stage_name}")  # Debugging print

                    # Ensure the stage is added to the flow and registry
                    if stage_name not in self.registry:
                        self.flow.add_stage(stage_name, self.stage_mapping.get(stage_name, None))
                        self.registry[stage_name] = {'inputs': [], 'outputs': []}
            except Exception as e:
                print(f"Failed to process stage: {line.strip()}, Error: {e}")

    import traceback

    def _parse_edges(self):
        """Parses the edges (relationships) from the DOT file, without using regex, and avoids duplication."""
        print("Parsing Edges (Manual Parsing):")

        for line in self.dot_lines:
            # Log each line before attempting to parse
            print(f"Processing line: {line.strip()}")

            # Only process lines that contain an edge (->)
            if "->" not in line:
                print(f"Skipping non-edge line: {line.strip()}")
                continue

            try:
                # Manually split the line by "->" and extract components
                parts = line.split("->")
                if len(parts) < 2:
                    print(f"Skipping invalid edge format: {line.strip()}")
                    continue

                from_stage = parts[0].strip().strip('"')  # Extract the 'from' stage
                to_stage_part = parts[1].strip()

                # Ensure that the second part contains both the 'to' stage and the label
                if "[" not in to_stage_part or "label=" not in to_stage_part:
                    print(f"Skipping invalid edge format: {line.strip()}")
                    continue

                # Split further to extract the 'to' stage and the label
                to_stage, label_part = to_stage_part.split("[", 1)
                to_stage = to_stage.strip().strip('"')  # Clean up the 'to' stage
                label_part = label_part.split("label=")[1].strip().strip('"').strip("];")

                # Fix trailing or leading whitespace/quotes in the label_part
                label_part = label_part.replace('"', '').strip()

                # Debugging print to see the extracted parts
                print(f"Adding edge from {from_stage} to {to_stage} with label {label_part}")

                # Add the edge to the flow
                self.flow.add_edge(from_stage, to_stage, label_part)

                # Avoid duplicating inputs or outputs
                if to_stage in self.registry and from_stage in self.registry:
                    if label_part not in self.registry[to_stage]['inputs']:
                        self.registry[to_stage]['inputs'].append(label_part)
                    if label_part not in self.registry[from_stage]['outputs']:
                        self.registry[from_stage]['outputs'].append(label_part)
                else:
                    print(f"Stage not found in registry: {from_stage} or {to_stage}")

            except Exception as e:
                print(f"Failed to process edge: {line.strip()}")
                # Use traceback to print the full error and stack trace
                print_traceback(e)

    def _write_registry_to_json(self):
        """Writes the generated registry to a JSON file."""
        with open(self.registry_output_path, 'w') as json_file:
            json.dump(self.registry, json_file, indent=4)
        print(f"Registry written to {self.registry_output_path}")

    def build_pipeline(self):
        """Builds the PloinkFlow object by parsing the DOT file and adding stages and edges."""
        self._parse_stages()  # Parse the stages (nodes)
        self._parse_edges()  # Parse the edges (relationships with context keys)
        self._write_registry_to_json()  # Write the registry to JSON
        return self.flow


