from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file
from google import genai
from google.genai import types


def call_function(function_call_part, verbose=False):
    func_args = function_call_part.args
    func_name = function_call_part.name


    working_directory = "calculator"
    # func_args["working_directory"] = "./calculator"

    callable_func = {"get_files_info": get_files_info, 
                     "get_file_content": get_file_content, 
                     "write_file": write_file,
                     "run_python_file": run_python_file}

    if func_name == "get_files_info":
        result = print(get_files_info(working_directory, **func_args))
    if func_name == "get_file_content":
        result = print(get_file_content(working_directory, **func_args))
    if func_name == "write_file":
        result = print(write_file(working_directory, **func_args))
    if func_name == "run_python_file":
        result = print(run_python_file(working_directory, **func_args))    
    if not func_name in callable_func.keys():
        return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=func_name,
                response={"error": f"Unknown function: {func_name}"},
            )
        ],
    )
        
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=func_name,
                response={"result": result},
            )
        ],
    )

    