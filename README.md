# Targeting Audit Dashboard

A rule-based governance watchdog that cross-references mock internal intelligence
databases against mock OSINT to flag verification failures before strike
authorization.

## What is does:
- Ingests mock internal targeting database and OSINT comparison data
- Applies governance policy rules based on DoD Directive 3000.09
- Flags stale data, under-reviewed targets, low confidence scores, and
  critical target type mismatches between internal and OSINT sources
- Visualizes risk levels (RED/YELLOW/GREEN) across all targets

## Built with:
- Python 3.9
- Streamlit
- Pandas

## Run locally:
pip install streamlit pandas
python3 -m streamlit run app.py
