import os

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)
    absolute_full_path = os.path.abspath(full_path)
    work_path_dir = os.path.abspath(working_directory)

    if not absolute_full_path.startswith(work_path_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        os.makedirs(os.path.dirname(absolute_full_path), exist_ok=True)
    
        with open(absolute_full_path, "w") as f:
            f.write(content)
            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except Exception as e:
        return f'Error: {e}'