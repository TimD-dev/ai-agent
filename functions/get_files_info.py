import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        
        def directory_meta_data(directory_path: str, names: list):
            if len(names) == 0:
                return "" 
            first = names[0]
            full = os.path.join(directory_path, first)
            line = f"{full}: file_size={os.path.getsize(full)}, is_dir={os.path.isdir(full)}"
            if os.path.isdir(full):
                sub = directory_meta_data(full, os.listdir(full))
            else:
                return line
            rest = directory_meta_data(directory_path, names[1:])
            return line +"\n"+ sub +"\n"+ rest 
        data = directory_meta_data(target_dir, os.listdir(target_dir))
        print(data)
        return f'Success: "{directory}" is within the working directory'
                


    except Exception as err:
        return f"Error: {err}"
        
    


