import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from functions.get_files_info import get_files_info
from functions.config import schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file
from functions.call_function import call_function

def main():
    load_dotenv()
    args = sys.argv[1]

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. The working directory will be "calculator".  You will also have access to the sub directory "pkg".  You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )


    if not args:
        print("Ai agent")
        print("uv run main.py [prompt goes here]")
        sys.exit(1)

    verbose_option = False

    try:
        if sys.argv[2] == "--verbose":
            verbose_option = True
    except IndexError:
        pass

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    user_prompt = " ".join(args)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    for i in range(0, 20):
        response = client.models.generate_content(
            model="gemini-2.0-flash-001", 
            contents=messages, 
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
        )
            # if not response.text == None:
            #     break


        # for candidate in response.candidates:
        #     messages.append(candidate.content)


        if verbose_option == True:
            print(f"User prompt: {user_prompt}")
            print()
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print()
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.candidates:
            for candidate in response.candidates:
                if candidate is None or candidate.content is None:
                    continue
                # result = call_function(function_call_part, verbose_option)
                messages.append(candidate.content)

        if response.function_calls:
            for function_call_part in response.function_calls:
                result = call_function(function_call_part, verbose_option)
                messages.append(result)
                

        else:
            print()
            print(response.text)
            print()
            return
            # print(messages)


    



if __name__ == "__main__":
    main()









  # if response.candidates[0].content.parts[0].function_call:
    #     function_call = response.candidates[0].content.parts[0].function_call
    #     call_function(function_call)
    #     if verbose_option == True:
    #         print(f"-> {response.parts[0].function_response.response}")
    #     # print(f"Calling function: {function_call.name} ({function_call.args})")