import subprocess
import logging

def run_python(file_path):
    logging.info(f"Running script: {file_path}")

    result = subprocess.run(
        ["python", file_path],
        capture_output=True,
        text=True
    )

    logging.info(f"Execution stderr: {result.stderr}")
    return result.stderr