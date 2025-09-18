import os

def get_files_info(working_directory, directory="."):
    absolute_path = os.path.join(working_directory, directory)
