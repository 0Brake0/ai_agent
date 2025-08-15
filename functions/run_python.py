import os
import subprocess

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