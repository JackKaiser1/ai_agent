from google import genai
from google.genai import types

MAX_CHARS = 10_000


# |get_files_info schema|
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

# |get_file_content schema|
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads files in the specified directory and stores their content, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file": types.Schema(
                type=types.Type.STRING,
                description="The file to read contents from.",
            ),
        },
    ),
)

# |write_files schema|
schema_write_files = types.FunctionDeclaration(
    name="write_files",
    description="Overwrites the information in a specified file with the procivded content argument.  If the specified files does not exist, it is to be created, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file": types.Schema(
                type=types.Type.STRING,
                description="The file to read and write contents from.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the given file",
            ),
        },
    ),
)

# |run_python_file schema|
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified python file with optional arguments.  Will not execute file if it does not end in .py, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file": types.Schema(
                type=types.Type.STRING,
                description="The python file to execute.",
            ),
        },
    ),
)
