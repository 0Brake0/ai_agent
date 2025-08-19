import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    absolute_full_path = os.path.abspath(full_path)
    work_path_dir = os.path.abspath(working_directory)
    if not absolute_full_path.startswith(work_path_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(absolute_full_path):
        return f'Error: File "{file_path}" not found.'
    if not absolute_full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        lines = []
        command = ["python", file_path] + args
        result = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)
        if result.stdout != "":
            lines.append(f"STDOUT: {result.stdout}")
        if result.stderr != "":
            lines.append(f"STDERR: {result.stderr}")
        if result.returncode != 0:
            lines.append(f'Process exited with code {result.returncode}')
        if not lines:
            return "No output produced."
            
        return "\n".join(lines)
    
    except Exception as e:
        return f"Error: exectuing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python function, constrained to the working directory and based on user input.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of a the file to run, relative to the working directory. If not provided, doesn't exist or outside of the working directory, returns an error",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)