import os
from config import *

def get_file_content( working_directory, file_path ):
    try:
        full_path = os.path.join(working_directory, file_path)
        # WARNING: this is a security to avoid giving full access to the ai agent
        # it has to work well and always
        if not os.path.abspath( full_path ).startswith( os.path.abspath( working_directory ) ):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        # this time, it's a FILE
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        # return the file with some "don't be too big" mangling
        with open(full_path, "r") as f:
            file_content_string = f.read()
            if len(file_content_string) > MAX_CHARS:
                file_content_string = file_content_string[0:MAX_CHARS]
                file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
            return file_content_string
    except Exception as e:
        # LLMs can't manage exceptions
        return f"Error: {e}"