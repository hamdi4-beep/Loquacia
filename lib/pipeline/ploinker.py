from lib.pipeline.ploink_flow import PloinkFactory
from lib.utils import change_to_project_root

# Ensure we are in the correct directory
change_to_project_root()

# Set up vault path and variable path for the wordlists
vault_path = "./Ploink"
var_path = "./var/wordlists"  # Path to the JSON files
dot_file_path = "./var/ploink_flow.dot"

# Initialize the factory with the DOT file
factory = PloinkFactory(dot_file_path, vault_path, var_path)

# Build the PloinkFlow object from the DOT file
ploink_flow = factory.build_pipeline()

if __name__ == '__main__':
    # Run the pipeline with user input
    user_input = input("Say Something:")
    ploink_flow.run(user_input)
