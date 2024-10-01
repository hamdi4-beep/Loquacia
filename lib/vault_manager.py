import os
import chardet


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
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Written to {file_path}")

    def read_from_folder(self, stage_name, message_id):
        """Reads content from a stage-specific folder in the vault using the message ID."""
        file_path = os.path.join(self.vault_path, stage_name, f'{message_id}.md')
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File for message ID {message_id} in {stage_name} does not exist.")

        return self.read_file(file_path)

    def read_file(self, file_path):
        """Reads a file with proper encoding detection using chardet."""
        with open(file_path, 'rb') as file:
            raw_data = file.read()  # Read the raw binary data
            result = chardet.detect(raw_data)  # Detect encoding
            encoding = result['encoding']  # Extract detected encoding

        print(f"Detected encoding for {file_path}: {encoding}")

        # Open the file using the detected encoding, handle errors by replacing problematic characters
        with open(file_path, 'r', encoding=encoding, errors='replace') as file:
            content = file.read()

        return content
