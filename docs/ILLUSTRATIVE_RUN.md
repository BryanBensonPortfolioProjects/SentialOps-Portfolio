# Illustrative Lean Six Sigma run | Outbound scan verification

[Portfolio home](../README.md) · [Genuine development screenshots and sample outputs](OUTPUT_EXAMPLES.md)

**Fictional, independently calculated portfolio simulation — not an actual VeriResolve run, customer result or proof of implementation.** This worked example was prepared separately from the software to illustrate the intended end-to-end workflow and the kinds of business artifacts an employer can review. It does not represent a live deployment. The original application screenshots and original synthetic SOP are linked separately above.

## Complete casebook and documents

- **[Download the seven-page illustrative casebook (PDF)](illustrative-run/Illustrative_Run_Casebook.pdf)**
- [Project charter (PDF)](illustrative-run/Illustrative_DMAIC_Charter.pdf)
- [Executive investigation report (PDF)](illustrative-run/Illustrative_Executive_Report.pdf)
- [Proposed SOP draft (PDF)](illustrative-run/Illustrative_SOP_Draft.pdf)
- [Fictional daily inspection data (CSV)](illustrative-run/daily-inspection-data.csv) · [Defect category check sheet (CSV)](illustrative-run/defect-categories.csv)
- [Standalone example calculation and document-generation script](illustrative-run/build.py) — not proprietary product source. The charts, calculations and PDFs can be regenerated with Python, NumPy, Matplotlib, ReportLab and pypdf.

## 1. Define — project charter and SIPOC

The fictional warehouse inspects 100 outbound orders daily across 20 baseline workdays. A project aims to lower the proportion of defective orders from 5% to at most 2.5%. The sample charter defines scope, CTQ, measurement and accountability.

[![Illustrative project charter and SIPOC](illustrative-run/charter-preview.png)](illustrative-run/Illustrative_DMAIC_Charter.pdf)

## 2. Measure — check sheet and Pareto chart

| Defect category | Baseline | Illustrative follow-up |
|---|---:|---:|
| Missing final scan | 50 | 10 |
| Wrong label | 25 | 14 |
| Duplicate label | 12 | 7 |
| Damaged label | 8 | 5 |
| Wrong staging lane | 5 | 4 |
| **Total** | **100** | **40** |

[![Calculated Pareto chart](illustrative-run/pareto.png)](illustrative-run/pareto.png)

**Decision:** The two leading categories represent 75% of baseline defects. Prioritize examining scan verification and label matching; frequency alone does not establish root cause.

## 3. Analyze — Fishbone and 5 Whys

[![Illustrative Fishbone diagram](illustrative-run/fishbone.png)](illustrative-run/fishbone.png)

| Why | Candidate explanation | Evidence to check in a real pilot |
|---|---|---|
| 1 | An order may be released without a final scan | Order / scan event logs |
| 2 | Confirmation may be bypassable | Workflow settings |
| 3 | The exception route may lack approval | Exception handling records |
| 4 | Work instructions may omit the gate | Current approved procedure |
| 5 | Monitoring may not reconcile missing scans | Order-to-scan reconciliation |

All causes are hypotheses and require verification. The fictional example intentionally does not invent evidence.

## 4. Improve — FMEA and value-stream mapping

[![Baseline and proposed value stream](illustrative-run/value-stream.png)](illustrative-run/value-stream.png)

| Failure mode | S / O / D | RPN | Proposed control | Assumed residual RPN |
|---|---|---:|---|---:|
| Missing final scan | 8 / 6 / 7 | 336 | Require match before release | 48 |
| Wrong label | 8 / 5 / 5 | 200 | Match order ID to label | 48 |
| Duplicate label | 7 / 4 / 5 | 140 | Flag repeated identifier | 28 |
| Damaged label | 5 / 3 / 4 | 60 | Reject unreadable code | 20 |
| Wrong staging lane | 6 / 3 / 5 | 90 | Confirm lane | 36 |

RPN = severity × occurrence × detection difficulty. Scores and residual ratings are illustrative assumptions, not measured risk reductions. The proposed process change adds a final-scan gate and assumes reduced queue delays.

## 5. Control — p-chart and control plan

[![Calculated p-chart of fictional inspection defect proportions](illustrative-run/p-chart.png)](illustrative-run/p-chart.png)

| Metric | Baseline | Fictional follow-up |
|---|---:|---:|
| Orders inspected | 2,000 | 2,000 |
| Defective orders | 100 | 40 |
| Defect proportion | 5.00% | 2.00% |
| Missing final scans | 50 | 10 |

The fictional series represents a 3-percentage-point absolute reduction (60% relative). A baseline p-chart uses a fixed 5.00% center, 0.00% lower control limit and 11.54% upper control limit. The synthetic comparison is not proof of sustained effectiveness, capability, or a causal relationship.

Control plan: inspect 100 orders daily, monitor trends; require a scan match before release, document exceptions, and obtain human approval and training before implementing the proposed SOP.

## 6. Executive investigation report

[![Illustrative completed executive investigation report](illustrative-run/report-preview.png)](illustrative-run/Illustrative_Executive_Report.pdf)

The report connects the fictional issue, proposed corrective action, comparative results and recommended evidence checks. At an assumed $85 per defective order, modeled gross rework cost changes from $8,500 to $3,400 — an illustrative difference of $5,100 per 2,000 orders, excluding implementation and monitoring costs. No actual savings are claimed.

## 7. Controlled SOP example

[![Illustrative sample SOP draft](illustrative-run/sop-preview.png)](illustrative-run/Illustrative_SOP_Draft.pdf)

The proposed document contains approval controls, procedure steps, exception handling, verification, records and a revision entry. It is explicitly a draft, not an approved operating procedure. Actual owners, safety requirements and deployment approvals must be supplied and verified by qualified people.

## Validation boundaries

This casebook is a separate synthetic example, not a record of software execution. It does not alter VeriResolve's readiness status, prove that every Lean Six Sigma tool is implemented, or claim production performance or customer use. Original product-produced exhibits and archived real application screens remain in [Actual tools, documents and reports](OUTPUT_EXAMPLES.md).

[Return to portfolio home](../README.md)
