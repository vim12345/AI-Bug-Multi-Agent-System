import json
import logging
import os
from orchestrator.graph import Orchestrator

# ✅ Ensure outputs folder exists
os.makedirs("outputs", exist_ok=True)

# ✅ Setup logging (traceability requirement)
logging.basicConfig(
    filename="outputs/trace.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ✅ Load inputs
with open("inputs/bug_report.json") as f:
    bug = json.load(f)

with open("inputs/logs.txt") as f:
    logs = f.read()

state = {"bug_report": bug, "logs": logs}

# ✅ Run orchestrator
logging.info("Starting main execution")
orch = Orchestrator()
result = orch.run(state)
logging.info("Execution finished")

# ✅ Final structured output
output = {
    "bug_summary": bug,
    "evidence": result["log_analysis"],
    "repro_steps": ["Run python outputs/repro_test.py"],
    "repro_artifact": result["repro_file"],
    "root_cause": result["fix"]["root_cause"],
    "patch_plan": result["fix"]["patch_plan"],
    "validation_plan": result["fix"]["validation_plan"],
    "confidence_score": result["fix"]["confidence"],
    "open_questions": result["fix"]["open_questions"],
    "review": result["review"]
}

# ✅ Save output
with open("outputs/result.json", "w") as f:
    json.dump(output, f, indent=4)

logging.info("Result saved to outputs/result.json")

print("Done")