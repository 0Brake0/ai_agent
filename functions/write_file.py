import os
from google.genai import types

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
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file, constrained to the working directory. If file doesn't exist, creates a file at the file path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of a the file to write, relative to the working directory. If not provided or outside of the working directory, returns an error",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Strings to be written about into the files.",
            ),
        },
        required=["file_path", "content"],
    ),
)