import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from functions.get_files_info import get_files_info


def main():
    load_dotenv()
    args = sys.argv[1]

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


    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages,)


    if verbose_option == True:
        print(f"User prompt: {user_prompt}")
        print()
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print()
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    print()
    print(response.text)
    print()
    print(sys.argv)
    


print(get_files_info("calculator", "../"))
# if __name__ == "__main__":
#     main()


