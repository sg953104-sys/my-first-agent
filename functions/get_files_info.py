import os
def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abp = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abp, directory))
        valid_target_dir = os.path.commonpath([abp, target_dir])
        if not valid_target_dir == abp:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        items = []
        for i in os.listdir(target_dir):
            i_path = os.path.join(target_dir, i)
            isdir = os.path.isdir(i_path)
            file_size = os.path.getsize(i_path)
            items.append(f"- {i}: file_size={file_size} bytes, is_dir={isdir}")
        return "\n".join(items)
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
