import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_path_abs = os.path.abspath(os.path.join(working_directory, file_path))

        if os.path.commonpath([working_dir_abs, file_path_abs]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not (os.path.exists(file_path_abs) and os.path.isfile(file_path_abs)):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path_abs.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'


        # os.makedirs(os.path.dirname(file_path_abs), exist_ok = True)

        command = ["python", file_path_abs]


        if args:
            command.extend(args)


        output = subprocess.run(
            command, cwd= working_dir_abs, capture_output=True, text=True, timeout=30
        )

        result = ''

        x = output.returncode
        if x != 0:
            result += f"Process exited with code {x}"

        
        if not output.stdout and not output.stderr:
            result += "No output produced"

        else:
            if output.stdout:
                result += f"STDOUT:\n{output.stdout}"
            if output.stderr:
                result += f"STDERR:\n{output.stderr}"

        return result


    except Exception as e:
        return f"Error: executing Python file: {e}"
