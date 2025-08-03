import os

def write_file(working_directory, file_path, content):
    try:
        full_path = os.path.join(working_directory, file_path)
        # WARNING: this is a security to avoid giving full access to the ai agent
        # it has to work well and always
        if not os.path.abspath( full_path ).startswith( os.path.abspath( working_directory ) ):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        # adapting opening mode
        if os.path.exists(full_path):
            if not os.path.isfile(full_path):
                return f'Error: File not found or is not a regular file: "{file_path}"'
            mode = "w"
        else:
            mode = "x"
        # doing the job
        with open(full_path, mode) as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        # LLMs can't manage exception the usual way
        return f"Error: {e}"