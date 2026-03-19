import pandas as pd


def build_initiative_table():
    rows = [
        ("Lead Intake Automation", "Intake", "Commercial Ops", "medium", "Power Apps"),
        ("Opportunity Triage", "Review", "Business Analyst", "low", "SharePoint"),
        ("Consent Tracking", "Data Handling", "Compliance", "high", "Power Automate"),
        ("Field Demo Scheduling", "Adoption", "Digital Team", "low", "M365"),
        ("Supplier Handover", "Integration", "Third-Party Ops", "medium", "SharePoint"),
        ("Commercial Dashboard", "Reporting", "Commercial Lead", "medium", "Power BI"),
    ]
    return pd.DataFrame(
        rows,
        columns=["initiative", "process_stage", "owner", "privacy_risk", "platform"],
    )


def build_process_map_rows(initiatives: pd.DataFrame):
    rows = initiatives.copy()
    rows["as_is"] = "Email/manual coordination"
    rows["to_be"] = "Tracked digital workflow with documented checkpoints"
    rows["data_flow"] = rows["platform"] + " -> reviewed output -> compliant reporting"
    return rows[["initiative", "as_is", "to_be", "data_flow"]]


def build_solution_register(initiatives: pd.DataFrame):
    register = initiatives.groupby("platform", as_index=False).agg(initiative_count=("initiative", "count"))
    control_map = {
        "Power Apps": "role-based access",
        "SharePoint": "document version control",
        "Power Automate": "approval logging",
        "M365": "standardised template controls",
        "Power BI": "audience-level dashboard permissions",
    }
    register["privacy_control"] = register["platform"].map(control_map)
    return register
