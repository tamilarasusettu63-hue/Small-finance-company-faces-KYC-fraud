from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "data" / "sample_loan_applications.csv")

# Explainable triage score. This is a review-priority aid, not a credit decision.
df["kyc_checklist_incomplete"] = 1 - df["kyc_checklist_complete"]
df["risk_score"] = (
    df["amount_above_branch_p95"] * 20
    + df["document_hash_seen_before"] * 35
    + df["kyc_checklist_incomplete"] * 20
    + df["scan_quality_low"] * 10
    + df["manual_override"] * 10
    + df["same_device_multiple_applications"] * 25
).clip(upper=100)

df["risk_band"] = pd.cut(
    df["risk_score"], bins=[-1, 19, 39, 100],
    labels=["Low", "Medium", "High"]
).astype(str)

def explain(row):
    flags = []
    rules = [
        ("amount_above_branch_p95", "amount above branch P95 (+20)"),
        ("document_hash_seen_before", "document fingerprint previously seen (+35)"),
        ("kyc_checklist_incomplete", "KYC checklist incomplete (+20)"),
        ("scan_quality_low", "scan quality low (+10)"),
        ("manual_override", "manual override recorded (+10)"),
        ("same_device_multiple_applications", "multiple applications from same device (+25)"),
    ]
    for col, label in rules:
        if row[col]:
            flags.append(label)
    return "; ".join(flags) if flags else "No rule triggered"

df["flag_explanation"] = df.apply(explain, axis=1)
df["recommended_action"] = df["risk_band"].map({
    "Low": "Standard KYC workflow; retain evidence",
    "Medium": "Supervisor verifies flagged fields",
    "High": "Enhanced human review; do not auto-decline",
})
df.to_csv(HERE / "outputs" / "risk_scoring_results.csv", index=False)
print(df[["loan_id", "branch_id", "risk_score", "risk_band",
          "flag_explanation", "recommended_action"]].to_string(index=False))
print("\nSaved outputs/risk_scoring_results.csv")
