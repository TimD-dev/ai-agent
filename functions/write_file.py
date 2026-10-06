import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        dir_name = os.path.dirname(target_dir)
        os.makedirs(dir_name, exist_ok=True)
        with open(target_dir, "w") as f:
             f.write(content)
             
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as err:
            return f"Error: writing to file: {err}"
