import os

def get_files_info(working_directory, directory='.'):
        try:
            working_dir_abs = os.path.abspath(working_directory)
            target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
            
            if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
                return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
            
            if not os.path.isdir(target_dir):
                return f'Error {directory} is not a directory'

            results = []
            for entry in os.scandir(target_dir):
                # if entry.is_file():
                    file_size =  entry.stat().st_size
                    is_dir = entry.is_dir() 
                    # print(f"- {entry.name}: file_size={file_size} bytes, is_dir={is_dir}")
                    results.append(f"- {entry.name}: file_size={file_size} bytes, is_dir={is_dir}")
                
            return '\n'.join(results)

        except Exception as e:
                return f"Error: {str(e)}"
