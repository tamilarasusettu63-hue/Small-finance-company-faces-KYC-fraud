# Client proposal: KYC fraud triage and audit-trail pilot

**Client:** Gold-loan and small-business finance company (12 branches)  
**Engagement:** 6-week discovery, prototype and controlled pilot

## Deliverables
1. **KYC process map:** current branch-to-HO workflow, control gaps and exception points.
2. **Risk-triage prototype:** explainable rules to flag duplicate document fingerprints, incomplete checklists, unusual amount patterns, poor scan quality, repeated device signals and manual overrides.
3. **Central review queue design:** branch-friendly dashboard with clear reasons, reviewer assignment and case status.
4. **Audit-trail specification:** reviewer, timestamp, evidence reference, decision rationale, override reason and closure history.
5. **Pilot report:** false-positive review, branch feedback, control gaps and rollout recommendations.

## Timeline
- Week 1: workshops, process mapping, data inventory and privacy/security review.
- Week 2: sample data model, rule definitions and baseline metrics.
- Weeks 3–4: prototype, branch dashboard and audit log design.
- Week 5: test with synthetic or properly anonymised historical data; train pilot users.
- Week 6: pilot evaluation, control tuning and handover.

## Rough cost
**₹1.5–₹2.5 lakh** for a six-week discovery and prototype pilot, assuming the client provides authorised data extracts and existing infrastructure. Production software licences, integrations, hosting, security testing, video KYC/DigiLocker/Aadhaar service charges and ongoing support are excluded. This is a planning estimate, not a vendor quote.

## Success measures
- **Target: zero fake-document loans** in the monitored pilot/rollout period, supported by preventive checks and independent verification. Zero cannot be guaranteed by a score alone.
- **100% audit trail coverage** for every loan: identity of reviewer, timestamp, evidence reference, action, reason and closure.
- Measure duplicate-document alert precision, false-positive rate, review turnaround time and unresolved exceptions.
- 100% of high-priority alerts receive documented human review before disbursement.
- Branch adoption and completion rates; monitor customer onboarding time to avoid unreasonable friction.

## Risks and controls
- **False positives / customer friction:** human review, reason-specific alerts, appeal/escalation route and threshold monitoring.
- **False negatives / new fraud patterns:** periodic rule review, independent verification and incident feedback.
- **Privacy / data residency:** validate India-hosted storage and processing, encryption, role-based access, retention and vendor locations before launch.
- **Regulatory change:** compliance/legal team to validate current RBI directions and applicable KYC/PMLA/UIDAI requirements; this proposal is not a legal opinion.
- **Branch adoption:** simple forms, short training, minimal duplicate entry and phased rollout.

## Client inputs
Current SOPs, branch-wise process maps, anonymised loan metadata, confirmed fraud/near-miss labels, audit findings, retention policy, IT/security architecture and compliance sign-off. Raw Aadhaar or identity documents are not needed for the initial prototype.
