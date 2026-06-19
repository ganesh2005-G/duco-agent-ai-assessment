# DuCO-Agent AI Assessment

## Overview

DuCO-Agent is an agentic AI system designed to assist patients with dual insurance coverage by coordinating benefits (COB), analyzing medical documentation, generating pre-authorization requests, and estimating out-of-pocket expenses.

## Features

* MRI Report Analysis
* Coordination of Benefits (COB) Calculation
* Pre-Authorization Letter Generation
* Cost Breakdown Visualization
* Streamlit-Based User Interface

## Project Structure

```
duco-agent-ai-assessment
│
├── app.py
├── requirements.txt
│
├── agents
│   ├── auth_agent.py
│   ├── cob_agent.py
│   ├── document_agent.py
│   └── intake_agent.py
│
├── utils
│   └── visualizer.py
│
├── data
├── outputs
└── docs
```

## Running the Project

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Sample Scenario

Patient: Aarav Sen

Diagnosis:

* Complete ACL Tear
* Medial Meniscus Tear

Procedure:

* CPT 29888 ACL Reconstruction
* CPT 29881 Meniscectomy

Estimated Cost:
₹4,50,000

## Output

* MRI Findings
* Cost Breakdown
* Cost Flow Visualization
* Pre-Authorization Letter

## Future Enhancements

* OCR for invoices and estimates
* Dynamic insurance rule engine
* PDF report extraction
* Multi-insurer workflow
* Audio summary generation
