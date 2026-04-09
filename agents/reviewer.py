class Reviewer:
    def run(self, state):
        return {
            "approved": True,
            "issues": [],
            "suggestions": [
                "Add type hints",
                "Add schema validation (e.g., Pydantic)",
                "Improve API error handling"
            ]
        }