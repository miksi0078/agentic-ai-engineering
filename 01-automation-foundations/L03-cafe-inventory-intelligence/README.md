# L03 — Café Inventory Intelligence V03

A nine-node rule-based n8n workflow that ranks low-stock products and independently summarizes the complete inventory. It reuses L02's synthetic dataset and calculation nodes.

```mermaid
flowchart LR
 A[Manual trigger] --> B[Inventory JSON] --> C[Split Out] --> D[Calculate inventory]
 D --> E[Filter] --> F[Sort descending] --> G[Limit 2] --> H[Aggregate priority list]
 D --> I[Summarize all records]
```

## Run locally

Import [workflow.json](workflow.json) into a compatible n8n instance and execute manually. No credentials or paid model required. The JSON is a shareable adaptation of the supplied export without local instance or workflow-level identifiers; clean-instance import is not yet tested.

| Metric | Sample result |
|---|---:|
| Products | 5 |
| Low stock | 3 |
| Potential sales value (PKR) | 14,900 |
| Total shortage | 16 |
| Average stock value (PKR) | 2,980 |
| Maximum stock value (PKR) | 8,500 |

Priority list: Juice (8 units shortage), Chai (5). Burger (3) is filtered into the low-stock path but excluded by Limit. All five products still reach Summarize. Stock value uses selling prices, not acquisition cost or realized revenue.

[Sample input](sample-input.json) · [Expected outputs](expected-output.json) · [Testing](TESTING.md)

This is not an autonomous AI agent or a live inventory service. Production use requires validation, handling zero matches, integration, notification, security and monitoring.
