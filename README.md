# Commercial Digital Workflow Hub

This proof-of-concept demonstrates process mapping, initiative tracking, and privacy-aware digital workflow support for a commercial digital business analyst context.

## What it shows

- A synthetic initiative register covering process stages, owners, privacy risk, and platform choices
- Current-state and future-state style process rows with simplified data flow notes
- A solution register summarising platform use and privacy controls
- A dashboard view for initiative mix and privacy risk across tools

## Why it fits the role

The Randstad Commercial Digital Business Analyst posting emphasizes business analysis, process maps, digital tooling, data privacy, and M365 solutions. This POC mirrors those themes in a lightweight but relevant workflow hub.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
pytest tests/ -q
```
