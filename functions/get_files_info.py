import os

def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    absolute_full_path = os.path.abspath(full_path)
    work_path_dir = os.path.abspath(working_directory)
    if not absolute_full_path.startswith(work_path_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    try:
        items_in_dir = os.listdir(full_path)
        file_list = []
        for item in items_in_dir:
            file_size = os.path.getsize(os.path.join(full_path, item))
            is_dir = os.path.isdir(os.path.join(full_path, item))
            file_info = f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
            file_list.append(file_info)
        return "\n".join(file_list)
    except Exception as e:
        return f"Error: {e}"
    #os.path.isfile(): file_size=os.path.getsize(), is_dir=is_dir()