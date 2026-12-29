# How I build with AI

[Employer overview](../README.md) · [Workplace automation](FINANCIAL_VARIANCE.md) · [VeriResolve executive overview](EXECUTIVE_OVERVIEW.md)

My role in these projects is product and workflow ownership: defining the problem, deciding what the system needs to accomplish, directing AI coding tools and examining their reported work against clear acceptance criteria. The tools help write implementation code, analyze defects and generate tests. I do not claim to have manually authored all source code.

## My process

| Step | What I do | Concrete evidence |
|---|---|---|
| Understand the need | Define the user, problem, data and expected decision | Workplace monthly variance review; VeriResolve operational improvement workflow |
| Specify the rules | Define valid inputs, edge cases, approvals and output | Strict dual-threshold variance review, duplicate-entry criteria, separation of estimates and verified financial results |
| Build and troubleshoot with AI | Use Claude Code, ChatGPT and other AI tools to direct implementation and revise the approach | Documented Excel compatibility and VBA iteration; VeriResolve independent audit/repair process |
| Verify the outcome | Request targeted tests and retain evidence of what passed or remains unresolved | Previous VeriResolve CI milestone; recorded calculation checks for the separately prepared variance companion |
| Document and iterate | Record what the system does, how people use it and limitations | Anonymized workflow case study, acceptance criteria, original app output examples and SOP previews |

## Example A — a failed approach, then a design change

The private workplace variance project has a documented version history. Its early delivery approach generated a VBA project outside Excel; the project notes record that Excel rejected it at runtime even though structural checks passed. The revised approach used Microsoft Excel Desktop's own automation to create and save the macro-enabled workbook, with compatibility repair for unsupported formula behavior. Later documented iterations removed duplicate controls, tied suggested comments to review targets and clarified the two-part threshold rule.

This is evidence of a documented troubleshooting process and design iteration, not a claim that the final workbook has been independently re-run or adopted by the client for this portfolio. [Anonymized case and standalone example](FINANCIAL_VARIANCE.md).

## Example B — protecting financial data from duplicate entries

For VeriResolve I documented a decision about preventing retry or duplicate-submission behavior from creating a second financial record without blocking two legitimate separate purchases of the same amount. The acceptance criteria require one record for retries or duplicate submissions, and two records for two different legitimate purchases.

[Read the decision and previous CI verification record](CASE_STUDY.md). The prior CI milestone is separate evidence, not proof that this specific repair was closed.

## Example C — making AI output accountable

I use evidence-based requirements to distinguish observed facts, calculations, human-reviewed conclusions and AI suggestions. A missing value is not zero; a proposed cause is not a verified cause; an estimated financial benefit is not a realized saving. Those distinctions are critical to reliable automation.

[Review product acceptance criteria](ARCHITECTURE.md) and [the original synthetic application outputs](OUTPUT_EXAMPLES.md).

## Where these skills transfer

The same approach can support AI implementation and solutions work, internal workflow and process automation, business data quality, reporting, and operations enablement. I can discuss how I would apply it to marketing operations or CRM workflows; I do not claim professional experience using specific platforms without evidence.

## What employers can inspect directly

- [43 archived application screens and explanations](DEMO_WALKTHROUGH.md)
- [Original synthetic application output examples](OUTPUT_EXAMPLES.md)
- [Fictional variance review examples and local calculation test results](FINANCIAL_VARIANCE.md)
- [Separate fictional Lean Six Sigma case study and calculated outputs](ILLUSTRATIVE_RUN.md)

The portfolio protects private source and client material, and differentiates local, earlier-revision evidence from current production readiness.
