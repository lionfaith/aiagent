import os

def get_files_info( working_directory, directory="." ):
    try:
        full_path = os.path.join(working_directory, directory)
        # WARNING: this is a security to avoid giving full access to the ai agent
        # it has to work well and always
        if not os.path.abspath( full_path ).startswith( os.path.abspath( working_directory ) ):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        # obvious check
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'
        # doing the job
        result = ""
        for file in os.listdir(full_path):
            fpath = os.path.join(full_path,file)
            fsize = os.path.getsize( fpath )
            f_is_dir = os.path.isdir( fpath )
            result = result + f" - {file}: file_size={fsize} bytes, is_dir={f_is_dir}\n"
        return result
    except Exception as e:
        # LLMs can't manage exception the usual way
        return f"Error: {e}"