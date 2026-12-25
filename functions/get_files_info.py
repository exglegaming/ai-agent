import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
	try:
		working_directory_absolute: str = os.path.abspath(working_directory)
		target_directory: str = os.path.normpath(os.path.join(working_directory_absolute, directory))

		if os.path.commonpath([working_directory_absolute, target_directory]) != working_directory_absolute:
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
		if not os.path.isdir(target_directory):
				return f'Error: "{directory}" is not a directory'
		
		files_info: list[str] = []
		for filename in os.listdir(target_directory):
			filepath: str = os.path.join(target_directory, filename)
			is_dir: bool = os.path.isdir(filepath)
			file_size: int = os.path.getsize(filepath)
			files_info.append(f"- {filename}: file_size={file_size}, is_dir={is_dir}")
		return "\n".join(files_info)
	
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
