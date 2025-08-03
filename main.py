import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from schema import *

from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file

def call_function(function_call_part: types.FunctionCall, verbose=False):
    name = function_call_part.name
    if verbose:
        print(f"Calling function: {name}({function_call_part.args})")
    else:
        print(f" - Calling function: {name}")
    actual_args = function_call_part.args.copy()
    actual_args["working_directory"] = "./calculator"
    fdict = {"get_file_content": get_file_content,
             "get_files_info": get_files_info,
             "run_python_file": run_python_file,
             "write_file": write_file}
    if not name in fdict:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=name,
                    response={"error": f"Unknown function: {name}"},
                )
            ],
        )
    result = fdict[name](**actual_args)
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=name,
                response={"result": result},
            )
        ],
    )
    

def main():
    # no more welcome
    # print("Hello from aiagent!")
    # arg management
    if len(sys.argv) <= 1:
        sys.exit(1)
    user_prompt = sys.argv[1]
    if len(sys.argv) >= 3 and sys.argv[2] == "--verbose":
        verbose_mode = True
    else:
        verbose_mode = False
    # starting the engine
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    # seting some hard coded practical value
    model_name = "gemini-2.0-flash-001"
    system_prompt = """
        You are a helpful AI coding agent.

        When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

        - List files and directories
        - Read file contents
        - Execute Python files with optional arguments
        - Write or overwrite files

        All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
        """

    # where we tell the AI which function it can use
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )
    # working things
    messages = [
        types.Content(role="user",parts=[types.Part(text=user_prompt)])
    ]
    config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt
        )
    
    # being verbose before the storm
    if verbose_mode:
        print(f"User prompt: {user_prompt}")
    
    # do the thing but in a LOOP
    for _ in range(0,20):
        try:
            response = client.models.generate_content(model=model_name,
                contents=messages, config=config)
            prompt_tokens = response.usage_metadata.prompt_token_count
            response_tokens = response.usage_metadata.candidates_token_count
            # checking candidates
            if response.candidates is not None:
                for c in response.candidates:
                    if verbose_mode:
                        print(f"{c.content}")
                    messages.append(c.content)
            # managing the function calls
            if response.function_calls is not None:
                for fc in response.function_calls:
                    # calling for false
                    # print(f"Calling function: {fc.name}({fc.args})")
                    # now we're calling for real
                    result = call_function(fc,verbose_mode)
                    if not hasattr(result.parts[0].function_response, "response"):
                        raise Exception("this function_call result has no parts[0].function_response.response, FATAL EXCEPTION OF SOME SORT!")
                    if verbose_mode:
                        print(f"-> {result.parts[0].function_response.response}")
                    messages.append( result )
                if verbose_mode:
                    print(f"Prompt tokens: {prompt_tokens}")
                    print(f"Response tokens: {response_tokens}")
            elif response.text is not None:
                if verbose_mode:
                    print(f"Prompt tokens: {prompt_tokens}")
                    print(f"Response tokens: {response_tokens}")
                print(response.text)
                break
        except Exception as e:
            print( f"Exception raised: {e}" )

if __name__ == "__main__":
    main()
