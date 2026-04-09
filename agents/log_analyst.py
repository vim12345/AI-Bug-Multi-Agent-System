import re

class LogAnalyst:
    def run(self, state):
        logs = state["logs"]

        error = re.findall(r"TypeError.*", logs)
        trace = re.findall(r"File .*", logs)

        return {
            "error_message": error[0] if error else "No error found",
            "stack_trace_excerpt": trace[0] if trace else "No trace found",
            "source": "logs.txt",
            "analysis": "Detected NoneType used in arithmetic operation"
        }