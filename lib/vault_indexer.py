import os
import mmap
import json
from collections import defaultdict
import spacy

from lib.utils import change_to_project_root
from lib.vault_manager import ObsidianVaultManager

# Load the spaCy model for key term extraction
nlp = spacy.load("en_core_web_md")

class VaultIndexer:
    DEFAULT_MMAP_SIZE = 1024 * 1024 * 100  # Default size for mmap (100MB)
    CHECKPOINT_INTERVAL = 100  # Save to mmap after processing every 100 responses

    def __init__(self, vault_manager, index_file="inverted_index.dat", mmap_size=None):
        """
        Initialize the VaultIndexer with the vault path and set up memory-mapped file for indexing.

        Parameters:
        - vault_manager: Instance of ObsidianVaultManager to manage the vault interactions.
        - index_file: Path to the file that will store the memory-mapped index.
        - mmap_size: Size of the memory-mapped file (in bytes). If not provided, DEFAULT_MMAP_SIZE is used.
        """
        self.vault_manager = vault_manager
        self.index_file = index_file
        self.mmap_size = mmap_size or self.DEFAULT_MMAP_SIZE
        self.inverted_index = {
            'tags': defaultdict(set),     # Map tags to message IDs
            'terms': defaultdict(set),    # Map terms to message IDs
            'toc': defaultdict(set),      # Map ToC sections to message IDs
            'message_ids': {},            # Map message IDs to metadata (tags, terms, ToC)
        }
        self.mmap_obj = None

        try:
            self.load_inverted_index()  # Try loading from memory-mapped file
        except Exception as e:
            print("Error loading inverted index. Building a new one.")
            self.inverted_index = {
                'tags': defaultdict(set),
                'terms': defaultdict(set),
                'toc': defaultdict(set),
                'message_ids': {}
            }

    def create_mmap_file(self):
        """
        Create or open the memory-mapped file with the defined size.
        """
        if not os.path.exists(self.index_file):
            with open(self.index_file, 'wb') as f:
                f.write(b'\x00' * self.mmap_size)  # Initialize the file with empty bytes

        self.mmap_file = open(self.index_file, 'r+b')
        self.mmap_obj = mmap.mmap(self.mmap_file.fileno(), self.mmap_size)

    def extract_key_terms(self, text):
        """
        Extract key terms from a given text using spaCy.
        """
        doc = nlp(text)
        terms = [chunk.text for chunk in doc.noun_chunks if len(chunk.text) > 1]
        return terms

    def build_inverted_index(self):
        """
        Traverse the vault, index messages by message ID, tags, content terms, and ToC sections.
        """
        self.create_mmap_file()  # Set up memory-mapped file

        # Traverse the vault directory and process each file
        for toc_section_folder in os.listdir(self.vault_manager.vault_path):
            toc_section_path = os.path.join(self.vault_manager.vault_path, toc_section_folder)

            if os.path.isdir(toc_section_path):
                for message_file in os.listdir(toc_section_path):
                    if message_file.endswith(".md"):
                        message_id = message_file.replace(".md", "")
                        content = self.vault_manager.read_from_folder(toc_section_folder, message_id)
                        self.index_message(content, message_id, toc_section_folder)

        # Final save after building the entire index
        self.save_inverted_index()

    def index_message(self, content, message_id, toc_section):
        """
        Index a single message (Ploink message) from the vault.
        """
        # Extract tags and key terms
        tags = self.extract_tags(content)
        terms = self.extract_key_terms(content)

        # Map message_id to its metadata
        self.inverted_index['message_ids'][message_id] = {
            'content': content,
            'toc': toc_section,
            'tags': tags,
            'terms': terms
        }

        # Index tags by mapping them to message IDs
        for tag in tags:
            self.inverted_index['tags'][tag].add(message_id)  # Store message ID for each tag

        # Index key terms by mapping them to message IDs
        for term in terms:
            self.inverted_index['terms'][term].add(message_id)  # Store message ID for each term

        # Index ToC section by mapping it to message IDs
        self.inverted_index['toc'][toc_section].add(message_id)  # Store message ID for ToC section

    def extract_tags(self, content):
        """
        Extract tags from the message content.
        This function assumes tags are prefixed with '#' in the content (e.g., #YautjaCulture).
        """
        tags = [word for word in content.split() if word.startswith("#")]
        print(f"Extracted tags: {tags}")  # Debugging: print the extracted tags
        return tags

    def save_inverted_index(self):
        """
        Save the inverted index to the memory-mapped file as a JSON structure.
        """

        # Custom JSON encoder that converts sets to lists
        def set_default(obj):
            if isinstance(obj, set):
                return list(obj)
            raise TypeError

        # Use the custom encoder to serialize the inverted index, converting sets to lists
        index_data = json.dumps(self.inverted_index, default=set_default).encode('utf-8')

        # Ensure the index fits in the allocated memory-mapped file size
        if len(index_data) > self.mmap_size:
            raise ValueError("Index size exceeds the memory-mapped file size. Consider increasing the mmap size.")

        # Write the index data into the memory-mapped file
        self.mmap_obj.seek(0)
        self.mmap_obj.write(index_data)
        self.mmap_obj.flush()

    def load_inverted_index(self):
        """
        Load the inverted index from the memory-mapped file if it exists and restore it as defaultdict(set).
        """
        self.create_mmap_file()

        # Read from the memory-mapped file
        self.mmap_obj.seek(0)
        index_data = self.mmap_obj.read(self.mmap_size).decode('utf-8').strip('\x00')

        if index_data:
            loaded_index = json.loads(index_data)

            # Restore defaultdict(set) for 'tags', 'terms', and 'toc'
            self.inverted_index = defaultdict(set, loaded_index)

            # Convert lists back to sets for relevant keys
            for key in ['tags', 'terms', 'toc']:
                if key in self.inverted_index:
                    self.inverted_index[key] = defaultdict(set,
                                                           {k: set(v) for k, v in self.inverted_index[key].items()})
        else:
            print("Memory-mapped file is empty. No index to load.")

    def search(self, search_type, search_value):
        """
        Optimized search function using the inverted index structure with sets for fast lookups.
        """
        print(f"Performing search for type: '{search_type}' and value: '{search_value}'")

        if search_type not in self.inverted_index:
            raise ValueError(
                f"Invalid search type '{search_type}'. Must be one of: {list(self.inverted_index.keys())}.")

        # Directly return the set of message IDs for the search_value
        return list(self.inverted_index[search_type].get(search_value, set()))  # Convert to list for output

    def close_mmap(self):
        """
        Close the memory-mapped object and file to free up resources.
        """
        if self.mmap_obj:
            self.mmap_obj.close()
        if self.mmap_file:
            self.mmap_file.close()



if __name__ == "__main__":
    # Example Usage:
    change_to_project_root()
    # Define the vault path where the markdown files are stored
    vault_path = "./Ploink"  # Replace with the actual path to the Obsidian vault

    # Create an instance of ObsidianVaultManager to handle file reading
    vault_manager = ObsidianVaultManager(vault_path)

    # Create the VaultIndexer and pass the vault manager into it
    indexer = VaultIndexer(vault_manager, mmap_size=1024 * 1024 * 50)  # 50MB memory-mapped file size

    # Build the inverted index from the vault structure
    indexer.build_inverted_index()

    # Perform searches: Search by tags, message IDs, content terms, or ToC sections
    print("Search by Tag:", indexer.search('tags', "#YautjaCulture"))
    print("Search by Message ID:", indexer.search('message_ids', "cosmic-crimson-panther"))
    print("Search by Term:", indexer.search('terms', "gestation"))
    print("Search by ToC:", indexer.search('toc', "3.4 Hybrid offspring and societal expectations"))

    # Close the memory-mapped file after usage
    indexer.close_mmap()
