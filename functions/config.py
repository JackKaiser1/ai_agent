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
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to read contents from.",
            ),
        },
    ),
)

# |write_files schema|
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites an existing file or writes to a new file if it does not exist, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to read and write contents from.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to a file as a string",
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
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to execute.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="The optional arguments to pass to the python code.",
            ),
        },
    ),
)
