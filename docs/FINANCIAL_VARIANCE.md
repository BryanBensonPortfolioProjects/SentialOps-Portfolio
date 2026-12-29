# Workplace financial variance automation | anonymized case study

[Employer overview](../README.md) · [How I build with AI](HOW_I_BUILD.md)

**Project context:** a work-related monthly property budget variance reporting automation project, developed with AI assistance. The underlying private repository has documented requirements, version history, operating instructions and VBA / Windows Excel builder files. No client name, workbook, confidential data, exact internal rule values or source are published here.

## The problem and my contribution

The goal was to reduce repetitive reporting work while retaining the existing report layout and preserving original financial values. I worked on the automation project using AI tools and defined the workflow to turn monthly accounting inputs into a reviewable variance report.

## Documented workflow

1. Import monthly accounting files in supported spreadsheet or delimited formats.
2. Map incoming accounting lines to the report structure without changing source values.
3. Recalculate the report and identify eligible lines where both the dollar and percentage thresholds are strictly exceeded.
4. Show the applicable note location and potential supporting comments.
5. Require evidence when the system cannot support an explanation.
6. Allow refresh and clearing of the current staged import.

## Documented iterations

| Earlier problem | Documented response |
|---|---|
| VBA generated outside the installed Excel environment was rejected at runtime | Use Excel Desktop automation to create and save the macro-enabled workbook through Excel itself |
| Formula compatibility error on target Excel | Compatibility repair through Excel |
| Double-stacked controls | Simplify the visible controls |
| Missing context for flagged rows | Add an instruction and suggested-comment review area |
| Ambiguous threshold behavior | Clarify both thresholds, strict inequalities and eligible report detail scope |

These are summarized from project records. I do not claim independently confirmed final client adoption, time savings, or a successful new Windows Excel execution in this portfolio session.

## Independent illustrative companion

The following results come from a separate fictional-data calculation example. The application source and test scripts are not distributed; the portfolio shows input/output examples and summarized verification.

This is a new AI-assisted, standalone portfolio example using fictional categories and thresholds. It is not a copy of the original workbook, its internal policy, or the original code. It does not implement Excel import, VBA, or live AI-generated comments.

The companion was designed to demonstrate:
- Editable budget and actual amounts, plus two customizable thresholds.
- Strict dual-threshold exception detection, including unfavorable and favorable variances.
- Excluded rows, missing amounts, and zero-budget review rather than unsupported percentages.
- Deterministic calculated totals with excluded rows not double counted.
- A local CSV export control and review statuses; no invented reasons.

### Sample output (calculated by the tested logic)

| Sample input | Calculated behavior |
|---|---|
| $4,000 budget / $4,700 actual | Evidence required |
| $3,000 budget / $3,500 actual | No note: dollar threshold is met but not exceeded |
| $20,000 budget / $21,000 actual | No note: percentage threshold is met but not exceeded |
| $2,500 budget / $1,800 actual | Evidence required; absolute variance exceeds both thresholds |
| Zero budget / $300 actual | Review zero budget; percentage is unknown |

Default demonstration thresholds: $500 and 5%. These values are fictional and do not represent client policy.

The eligible-row sample totals are $29,500 budget, $31,300 actual, $1,800 net variance, two explanation-required rows and one zero-budget review. They are fictional amounts, not savings or workplace financial data.

## Verification summary

- [13 local calculation checks passed](variance-demo/validation-results.txt).
- Browser end-to-end verification was blocked by the unavailable Chromium executable in the workspace; no claim of browser, mobile or download execution success is made.

The companion was generated with ChatGPT for this portfolio as a new generic implementation. Both its source and the original automation project remain private; only example outputs and summarized results are shared.
