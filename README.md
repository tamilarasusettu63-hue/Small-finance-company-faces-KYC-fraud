# KYC risk triage prototype

## What it does
A small, explainable, rule-based score prioritises sample loan applications for human review. Each flag includes the rule that caused it. The score is **not** a fraud finding, credit score, loan approval or rejection decision.

## Dataset source
`data/sample_loan_applications.csv` is synthetic data created for this exercise. It is not sourced from a lender, public registry or real customer file. The column `document_hash_seen_before` represents a hypothetical duplicate-document fingerprint match; no actual document hashes or documents are included.

## Run
1. Install Python 3.10+.
2. Run `python -m pip install pandas matplotlib`.
3. From this folder run `python risk_scoring.py`.
4. Review `outputs/risk_scoring_results.csv`, `outputs/branch_risk_summary.csv` and `outputs/kyc-risk-dashboard.png`.

## Scoring rules
- Loan amount above branch P95 baseline: +20
- Document fingerprint previously seen: +35
- KYC checklist incomplete: +20
- Low scan quality: +10
- Manual override recorded: +10
- Multiple applications from same device: +25

Bands: Low 0–19; Medium 20–39; High 40+. Scores cap at 100. These are illustrative weights and thresholds, not statistically validated. Calibrate only on legally obtained, representative, independently labelled data and monitor false positives/negatives.

## Review workflow
- Low: continue standard KYC and retain evidence.
- Medium: supervisor verifies the specific flagged fields.
- High: enhanced human review; independently verify documents through approved sources and record the outcome. Never auto-decline or automatically accuse a customer based on this score.
- For every case, store reviewer ID, timestamp, reason, evidence reference, action taken and closure note in an immutable or tamper-evident audit log.

## AI use and checks performed
AI assistance was used to draft code, documentation, sample data and the dashboard layout. I checked that the score equals the sum of triggered rule weights, that explanations match triggered fields, that the output contains no real personal data, and that high scores route to human review rather than automated rejection. The dataset and weights are illustrative; they have not been validated against real fraud outcomes.

## Production safeguards
Do not email KYC scans as an uncontrolled workflow. Use an approved secure document-management/onboarding system with encryption in transit and at rest, least-privilege branch access, access logging, retention/deletion rules, incident handling and India data-residency validation. Integrations with DigiLocker, Aadhaar e-KYC or video KYC must use authorised providers and current legal/regulatory requirements. This prototype does not implement those integrations or establish RBI compliance.
