from config import MAX_CHARS
import os
from google.genai import types

def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    absolute_full_path = os.path.abspath(full_path)
    work_path_dir = os.path.abspath(working_directory)
    if not absolute_full_path.startswith(work_path_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(full_path, "r") as f:
            file_content = f.read(MAX_CHARS + 1)
        if len(file_content) > MAX_CHARS:
            file_content = file_content[:MAX_CHARS] + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except Exception as e:
        return f"Error: {e}"
    
    return file_content

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns a string of the file up to {MAX_CHARS} characters, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of a the file to read from, relative to the working directory. If not provided, doesn't exist or outside of the working directory, returns an error",
            ),
        },
    ),
)