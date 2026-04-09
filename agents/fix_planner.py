class FixPlanner:
    def run(self, state):
        return {
            "root_cause": "NoneType used in arithmetic without validation (confirmed by logs and repro failure)",
            "confidence": 0.93,
            "patch_plan": {
                "file": "app.py",
                "change": "Add null check before computation",
                "patch_code": "if x is None: raise ValueError('Input cannot be None')"
            },
            "validation_plan": [
                "Test null input → expect ValueError",
                "Test valid integer input → expect correct result",
                "Test edge cases (empty input, invalid types)"
            ],
            "open_questions": [
                "Should None be allowed or defaulted?",
                "Should API return HTTP 400 instead of exception?"
            ]
        }