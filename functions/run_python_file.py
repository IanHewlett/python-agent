import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file_path):
            return f'Error: File "{file_path}" not found.'

        if not abs_file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'

        cmd = ["python", abs_file_path]
        if args:
            cmd.extend(args)

        return_object = subprocess.run(cmd, cwd=abs_working_dir, timeout=30, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        if return_object.returncode is not None:
            # return_string = "STDOUT: {}\nSTDERR: {}".format(return_object.stdout.decode('utf-8'), return_object.stderr.decode('utf-8'))
            return_string = f"STDOUT: {return_object.stdout}\nSTDERR: {return_object.stderr}\n"
            if return_object.returncode != 0:
                return_string += f"Process exited with code {return_object.returncode}"
        else:
            return "No output produced"

        return return_string

    except Exception as e:
        return f"Error: executing Python file: {e}"
