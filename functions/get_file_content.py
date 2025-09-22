import os
# from config import MAX_CHARS
MAX_CHARS = 10_000

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    # if file_path == ".":
    #     abs_file_path = abs_working_dir

    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    # print(abs_file_path)
    # print()
    # print(abs_working_dir)
    # print(abs_file_path)

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    with open(abs_file_path) as f:
        file_content_str = f.read(MAX_CHARS)

    if len(file_content_str) == MAX_CHARS:
        file_content_str += f'[...File "{file_path}" truncated at 10000 characters]'

    return file_content_str

# print(get_file_content("functions", "textfile.txt"))
    

    