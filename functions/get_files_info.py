import os
# from google import genai
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    if directory == ".":
        abs_dir = os.path.abspath(working_directory)

    # print()
    # print(abs_working_dir)

    abs_dir = os.path.abspath(os.path.join(working_directory, directory))

    if not abs_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(abs_dir):
        return f'Error: "{directory}" is not a directory'
    
    contents = os.listdir(abs_dir)

    content_str = ""
    if contents == []:
        return f"Error: {directory} is empty"
    for content in contents:
        location = os.path.join(abs_dir, content)
        content_str += f"- {content}: file_size={os.path.getsize(location)} bytes, is_dir={os.path.isdir(location)}\n"
    return content_str

# print(get_files_info("functions", "."))


  














# get_files_info(".")
