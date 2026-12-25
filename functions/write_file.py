import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
	try:
		abs_working_dir: str = os.path.abspath(working_directory)
		abs_file_path: str = os.path.normpath(os.path.join(abs_working_dir, file_path))

		if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
			return f'Error: Cannot write "{file_path} as it is outside the permitted working directory'
		if os.path.isdir(file_path):
			return f'Error: Cannot write to "{file_path}" as it is a directory'

		os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)

		with open(abs_file_path, "w") as f:
			f.write(content)
		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
	
	except Exception as e:
		return f"Error: writing to file: {e}"


schema_write_file = {
	"type": "function",
	"function": {
		"name": "write_file",
		"description": "Lists the content of files in a specified directory relative to the working directory, providing the content of the file up to a 10,000 characters",
		"parameters": {
			"type": "object",
			"properties": {
				"directory": {
					"type": "string",
					"description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
				},
				"file_path": {
					"type": "string",
					"description": "File path to the file wanting to read/run",
				},
				"content": {
					"type": "string",
					"description": "The contents to write to the file",
				}
			},
			"required": ["file_path", "content"],
		},
	},
}
