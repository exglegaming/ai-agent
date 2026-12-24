import os


def get_file_content(working_directory: str, file_path: str) -> str:
	try:
		working_directory_absolute: str = os.path.abspath(working_directory)
		target_directory: str = os.path.normpath(os.path.join(working_directory_absolute, file_path))

		if os.path.commonpath([working_directory_absolute, target_directory]) != working_directory_absolute:
			return f'Error: Cannot read: "{file_path} as it is outside the permitted working directory'
		if not os.path.isfile(file_path):
			return f'Error: File not found or is not a regular file: "{file_path}"'
		
	except Exception as e:
		return f"Error: {e}"