import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    try:
        full_path = os.path.join(working_directory, file_path)
        # WARNING: this is a security to avoid giving full access to the ai agent
        # it has to work well and always
        if not os.path.abspath( full_path ).startswith( os.path.abspath( working_directory ) ):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        # existential checkings
        if os.path.exists(full_path):
            if not os.path.isfile(full_path):
                return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            return f'Error: File "{file_path}" not found.'
        if not full_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        # doing the job
        actual_args = ["python3", os.path.abspath( full_path )] + args
        completed_process = subprocess.run( actual_args, timeout=30, capture_output=True, text=True )
        # constructing the return value
        result = ""
        if completed_process.stdout != "":
            result += f"STDOUT: {completed_process.stdout}\n"
        if completed_process.stderr != "":
            result += f"STDERR: {completed_process.stderr}\n"
        if completed_process.stdout == "" and completed_process.stderr == "":
            result += "No output produced."
        if completed_process.returncode > 0:
            result += f"Process exited with code {completed_process.returncode}\n"
        return result
    except Exception as e:
        # LLMs can't manage exception the usual way
        return f"Error: executing Python file: {e}"