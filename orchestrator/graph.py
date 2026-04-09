import logging
from agents.triage import TriageAgent
from agents.log_analyst import LogAnalyst
from agents.repro_agent import ReproAgent
from agents.fix_planner import FixPlanner
from agents.reviewer import Reviewer
from tools.executor import run_python

class Orchestrator:
    def __init__(self):
        self.triage = TriageAgent()
        self.logs = LogAnalyst()
        self.repro = ReproAgent()
        self.fix = FixPlanner()
        self.review = Reviewer()

    def run(self, state):
        logging.info("Starting workflow")

        state["triage"] = self.triage.run(state)
        logging.info("Triage Agent completed")

        state["log_analysis"] = self.logs.run(state)
        logging.info("Log Analyst completed")

        state = self.repro.run(state)
        logging.info("Reproduction Agent completed")

        execution = run_python(state["repro_file"])
        state["execution"] = execution
        logging.info("Execution tool completed")

        state["fix"] = self.fix.run(state)
        logging.info("Fix Planner completed")

        state["review"] = self.review.run(state)
        logging.info("Reviewer Agent completed")

        logging.info("Workflow finished")
        return state