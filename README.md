# DuCO-Agent AI Assessment

A small Streamlit demonstration of an insurance coordination workflow. The current implementation uses fixed sample values and placeholder document output; it is not an automated medical-document analysis system.

## What the demo does

When you click **Run Full Assessment**, `app.py`:

1. Calls `DocumentAgent.read_mri_report()`, which currently returns a hard-coded sample report. It does not parse the PDF path passed to it.
2. Calls `COBAgent.calculate()`, which uses fixed payment amounts for the sample procedure.
3. Writes a cost distribution chart to `outputs/cost_flow.png`.
4. Generates a fixed pre-authorization letter with `AuthAgent`.

`IntakeAgent` is present but is not called by the Streamlit workflow. No insurance rules, OCR, model inference, or real claim adjudication are implemented.

## Technology

- Python and Streamlit for the demo interface
- Matplotlib for the cost chart
- PDF-related packages are listed in `requirements.txt`, but the current document agent does not use them

## Project layout

```text
.
├── app.py
├── agents/
│   ├── auth_agent.py
│   ├── cob_agent.py
│   ├── document_agent.py
│   └── intake_agent.py
├── data/          # sample inputs
├── outputs/       # generated chart
├── requirements.txt
└── utils/visualizer.py
```

## Run locally

Use Python 3.10 or newer and create a virtual environment:

```bash
python -m venv .venv
```

Activate it, then install dependencies and launch Streamlit:

```bash
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. The chart is saved to `outputs/cost_flow.png`; the repository currently includes that output folder.

## Sample data and privacy

The repository contains sample medical and billing documents. Confirm that every sample is synthetic and contains no personal or protected health information before sharing or keeping it public. The app currently does not read these files as part of its assessment flow.

## Limitations and next steps

This is an assessment scaffold, not a production or clinical tool. Payment values and letter text are fixed, there is no input validation or error handling around the workflow, and no automated tests are present in the inspected tree. Useful next work would be to accept user-provided input, implement and test real document extraction, make COB calculations configurable, and add clear synthetic fixtures.

## Verification status

The repository was inspected through its source and configuration. The app and dependencies were not executed as part of this documentation change, so runtime behavior is not claimed as verified.
