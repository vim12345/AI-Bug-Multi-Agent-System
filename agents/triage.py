class TriageAgent:
    def run(self, state):
        bug = state["bug_report"]

        return {
            "title": bug.get("title"),
            "symptoms": bug.get("description"),
            "expected_behavior": bug.get("expected"),
            "actual_behavior": bug.get("actual"),
            "environment": bug.get("environment"),
            "severity": "High"
        }