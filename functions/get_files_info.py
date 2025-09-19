import os


# - README.md: file_size=1032 bytes, is_dir=False
# - src: file_size=128 bytes, is_dir=True
# - package.json: file_size=1234 bytes, is_dir=False


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    if directory == ".":
        # directory = working_directory
        abs_dir = os.path.abspath(working_directory)


    abs_dir = os.path.abspath(os.path.join(working_directory, directory))

        
    # print(f"Working Directory: {abs_working_dir}")
    # print(f"Directory: {abs_dir}")
    # print()


    if not abs_dir.startswith(abs_working_dir):
        # print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(abs_dir):
        # print(f'Error: "{directory}" is not a directory')
        return f'Error: "{directory}" is not a directory'
    
    contents = os.listdir(abs_dir)

    content_str = ""
    if contents == []:
        return f"Error: {directory} is empty"
    for content in contents:
        location = os.path.join(abs_dir, content)
        content_str += f"- {content}: file_size={os.path.getsize(location)} bytes, is_dir={os.path.isdir(location)}\n"
    # print(content_str)
    return content_str
    # print(contents)  


  














# get_files_info(".")
