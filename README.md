# DuCO-Agent AI Assessment

[![Python checks](https://github.com/ganesh2005-G/duco-agent-ai-assessment/actions/workflows/tests.yml/badge.svg)](https://github.com/ganesh2005-G/duco-agent-ai-assessment/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Demo-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=flat-square)

A lightweight **Streamlit** assessment prototype illustrating a dual-insurance Coordination of Benefits (COB) workflow with modular agent stubs, a Matplotlib cost-flow chart, and a pre-authorization letter template.

> **Scope Note**: The current implementation uses fixed sample scenario values rather than dynamic PDF parsing, live OCR, or model inference. It is an assessment prototype, not a production or clinical tool.

---

## Workflow Architecture

```mermaid
flowchart LR
    U["User clicks Run Full Assessment"] --> DOC["DocumentAgent\n(returns sample MRI text)"]
    DOC --> COB["COBAgent\n(fixed 70% / 20% / 10% split)"]
    COB --> VIZ["visualizer.py\n(outputs/cost_flow.png)"]
    COB --> AUTH["AuthAgent\n(templated pre-auth letter)"]
    VIZ --> UI["Streamlit UI"]
    AUTH --> UI
```

---

## What Is Implemented

- **Streamlit Interface (`app.py`)**: Single-page demo triggered by **Run Full Assessment**.
- **`DocumentAgent` (`agents/document_agent.py`)**: Stub returning sample MRI findings (`Complete ACL Tear`, `Medial Meniscus Tear`)—does not currently parse the supplied PDF path.
- **`COBAgent` (`agents/cob_agent.py`)**: Computes the sample dual-insurer breakdown (`₹4,50,000` total: `₹3,15,000` primary, `₹90,000` secondary, `₹45,000` patient out-of-pocket).
- **`AuthAgent` (`agents/auth_agent.py`)**: Generates a templated pre-authorization letter referencing `CPT 29888` and `CPT 29881`.
- **`IntakeAgent` (`agents/intake_agent.py`)**: Present as an unused scaffold for future intake parsing.
- **Cost Chart (`utils/visualizer.py`)**: Saves and displays a Matplotlib bar chart at `outputs/cost_flow.png`.
- **Automated Tests & CI**: `tests/test_agents.py` verifies COB balance arithmetic and pre-authorization template contents via GitHub Actions.

---

## Demo Output Preview

<p align="center">
  <img src="outputs/cost_flow.png" alt="DuCO-Agent Cost Flow Bar Chart" width="48%" />
  <img src="screenshots/app_overview.png" alt="DuCO-Agent Streamlit Interface Screenshot" width="48%" />
</p>

---

## Project Structure

```text
duco-agent-ai-assessment/
├── app.py                     # Streamlit demo entrypoint
├── agents/
│   ├── auth_agent.py          # Templated pre-authorization generator
│   ├── cob_agent.py           # Sample dual-insurer COB calculator
│   ├── document_agent.py      # Sample MRI report stub
│   └── intake_agent.py        # Unused intake scaffold
├── data/                      # Sample assessment input assets
├── outputs/cost_flow.png      # Generated Matplotlib cost chart
├── screenshots/               # Streamlit UI screenshots
├── tests/test_agents.py       # Unit tests
├── utils/visualizer.py        # Matplotlib chart generator
├── .github/workflows/tests.yml
├── .gitignore
├── requirements.txt
└── requirements-dev.txt
```

---

## Run Locally

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
# .\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
streamlit run app.py
```

---

## Running Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -v
```

---

## Future Enhancements

- Parse uploaded PDFs and invoices dynamically instead of returning fixed sample strings.
- Replace static COB amounts with configurable policy deductibles, co-pays, and coverage limits.
- Wire `IntakeAgent` into the Streamlit workflow with input validation.
- Trim `requirements.txt` to only direct runtime dependencies.

---

## License

No explicit license file is currently included in this repository. All rights reserved by the author unless otherwise specified.
