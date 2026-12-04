# From an ICP to a lead scoring workflow

An ideal customer profile (ICP) describes companies most likely to benefit from your offering. A lead score converts selected criteria into a repeatable prioritisation rule. It is a hypothesis, not a probability of a sale.

## Example rule set

| Criterion | Rule | Points |
|---|---|---:|
| Industry | SaaS, software or IT services | 30 |
| Employees | 10–200 inclusive | 30 |
| Region | Nigeria, Ghana or United Kingdom | 20 |
| Buying signal | Hiring, funding or expansion | 20 |

High: 80–100; medium: 50–79; low: 0–49. These weights and regions are example design choices, not market research findings.

## Workflow

1. Define a specific offer and the customer problem.
2. Fill in the ICP template and choose verifiable attributes.
3. Collect authorised company data in a CSV using the example headers. Use one signal per row and record its source separately when using real data.
4. Run the scorer and inspect reasons before acting on a ranking.
5. Review a sample of high and low scores manually. Record false positives, missing data and qualified conversations.
6. Revise weights against evidence; repeat the same evaluation on new data.

## Limitations

Missing or unrecognised values score zero. The script does not verify data freshness, deduplicate companies, infer intent, or predict buying outcomes. A high score is not permission to contact anyone. The output preserves input columns and should be treated as untrusted data when opened in spreadsheet software, particularly for files from unknown sources.
