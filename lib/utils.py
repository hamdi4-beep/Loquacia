import traceback


def change_to_project_root():
    for i in range(6):
        if '.git' in os.listdir():
            break
        os.chdir('..')


def print_traceback(exc: Exception):
    # Get the full traceback as a string and print it
    traceback_str = ''.join(traceback.format_exception(type(exc), exc, exc.__traceback__))
    print(traceback_str)


import os


def write_directory_structure_to_markdown(root_dir, output_file):
    with open(output_file, 'w') as f:
        f.write(f"# Directory Structure and Python File Contents\n\n")

        for foldername, subfolders, filenames in os.walk(root_dir):
            # Ignore hidden directories (starting with '.')
            subfolders[:] = [d for d in subfolders if not d.startswith('.')]

            # Filter out any files that aren't Python files
            py_files = [file for file in filenames if file.endswith('.py')]

            # Only process directories that contain at least one .py file
            if py_files:
                folder_relative = os.path.relpath(foldername, root_dir)
                f.write(f"## Directory: `{folder_relative}`\n\n")

                for filename in py_files:
                    file_path = os.path.join(foldername, filename)
                    f.write(f"### File: `{file_path}`\n\n")
                    f.write(f"```python\n")
                    try:
                        with open(file_path, 'r') as py_file:
                            content = py_file.read()
                            f.write(content + '\n')
                    except Exception as e:
                        f.write(f"# Could not read file: {e}\n")
                    f.write(f"```\n\n")


if __name__ == "__main__":
    change_to_project_root()
    root_directory = os.getcwd()
    output_md_file = 'Ploink/directory_structure.md'

    write_directory_structure_to_markdown(root_directory, output_md_file)
