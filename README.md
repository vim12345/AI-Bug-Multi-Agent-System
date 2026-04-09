# 🧠 AI Bug Multi-Agent System

## 📌 Overview

This project implements a **multi-agent system** that analyzes a bug report and logs, reproduces the issue, and generates a structured root-cause analysis along with a patch plan.

The system simulates an automated debugging assistant used by engineering teams.

---

## 🎯 Features

- Multi-agent orchestration (Triage, Log Analysis, Reproduction, Fix Planning, Review)
- Automatic bug reproduction using generated Python script
- Execution of repro script to validate failure
- Structured root cause and patch plan generation
- Evidence extraction from logs
- Full traceability using logging system

---

## 🧩 Agent Architecture

| Agent | Responsibility |
|------|--------------|
| Triage Agent | Extracts symptoms, expected vs actual behavior |
| Log Analyst Agent | Parses logs and extracts errors and stack traces |
| Reproduction Agent | Generates minimal reproducible script |
| Fix Planner Agent | Identifies root cause and suggests patch |
| Reviewer Agent | Validates fix and suggests improvements |

---

## ⚙️ Input Mode

**Option B: Bug Report + Logs (No repository required)**

### Inputs:
- `inputs/bug_report.json`
- `inputs/logs.txt`

---

## 📂 Project Structure

```
ai_bug_multiagent/
│
├── agents/           # Multi-agent implementations
├── tools/            # Execution and utility tools
├── orchestrator/     # Workflow controller
├── inputs/           # Bug report and logs
├── outputs/          # Generated files
│   ├── repro_test.py
│   ├── result.json
│   └── trace.log
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🚀 Setup

### 1. Clone the repository

```
git clone <your-repo-link>
cd ai_bug_multiagent
```

### 2. Create virtual environment (optional)

```
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```
python main.py
```

---

## 📊 Outputs

### 1. Reproduction Script

```
outputs/repro_test.py
```

- Minimal script that reproduces the bug
- Always fails due to intentional error

---

### 2. Structured Output

```
outputs/result.json
```

Contains:

- Bug summary
- Evidence from logs
- Reproduction steps
- Root cause
- Patch plan
- Validation plan
- Confidence score
- Reviewer feedback

---

### 3. Trace Logs

```
outputs/trace.log
```

Logs include:

- Agent execution steps
- Tool calls
- Execution output

---

## 🔍 Example Workflow

1. Load bug report and logs  
2. Analyze symptoms and extract errors  
3. Generate reproduction script  
4. Execute script to reproduce failure  
5. Identify root cause  
6. Suggest patch and validation steps  
7. Output structured JSON  

---

## 🧪 Reproducibility

The system guarantees reproducibility:

```
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

---

## 🛠 Tools Used

- Python (Core language)
- subprocess (execution)
- logging (traceability)
- regex (log parsing)

---

## 📈 Design Highlights

- Modular multi-agent architecture
- Deterministic workflow execution
- Explicit tool usage inside agents
- Clear separation of concerns
- Strong traceability for debugging

---

## 🎥 Demo

The demo showcases:

- Running the system
- Generated reproduction script
- Execution failure
- Final structured output
- Trace logs

---

## ✅ Requirements Satisfaction

✔ Multi-agent orchestration  
✔ Tool usage (execution + parsing)  
✔ Minimal reproducible artifact  
✔ Structured output (JSON)  
✔ Traceability with logs  

---

## 🏁 Conclusion

This system demonstrates a robust approach to automated debugging using multi-agent coordination, suitable for real-world engineering workflows.