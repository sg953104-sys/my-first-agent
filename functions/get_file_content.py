from config import limited_length
import os
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absoulte = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absoulte, file_path))
        valid = os.path.commonpath([target_dir, absoulte])
        if not valid == absoulte:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_dir, "r") as f:
            content = f.read(limited_length)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {limited_length} characters]'
        return content
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and returns the content of a specified file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the file to read, relative to the working directory.",
                },
            },
            "required": ["file_path"],
        },
    },
}
