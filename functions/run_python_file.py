import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))


    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    completed_proc = subprocess.run(["python3", abs_file_path], timeout=30, capture_output=True, cwd=abs_working_dir, check=True)

    try:
        if completed_proc == None:
            return "No output produced."
        return f"""
        STDOUT: {completed_proc.stdout}
        STDERR: {completed_proc.stderr}"""
    except subprocess.CalledProcessError as e:
        return f"""
        STDOUT: {completed_proc.stdout}
        STDERR: {completed_proc.stderr}
        Process exited with code {e.returncode}"""


    