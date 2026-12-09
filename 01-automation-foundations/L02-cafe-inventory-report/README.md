# L02 — Café Inventory Report V02

Processes a JSON array of five synthetic café products using seven n8n nodes. The original workflow was executed on the learner's local instance.

## Workflow

```mermaid
flowchart LR
 A[Manual trigger] --> B[Edit Fields: JSON]
 B --> C[Split Out]
 C --> D[Calculate inventory]
 D --> E{Stock below threshold?}
 E -->|3 items| F[Restock required / High]
 E -->|2 items| G[Stock sufficient / Normal]
```

## Run locally

Import [workflow.json](workflow.json) into n8n and execute manually. The inventory dataset is embedded in the first Edit Fields node. No credentials are required. The public workflow is adapted from the supplied export with instance and workflow-level identifiers removed; it has not been reimported independently.

## Sample results

| Product | Stock | Threshold | Stock value (PKR) | Shortage | Priority |
|---|---:|---:|---:|---:|---|
| Chai | 5 | 10 | 500 | 5 | High |
| Coffee | 20 | 10 | 5000 | 0 | Normal |
| Burger | 2 | 5 | 900 | 3 | High |
| Pizza | 10 | 10 | 8500 | 0 | Normal |
| Juice | 0 | 8 | 0 | 8 | High |

Total potential sales value: **PKR 14,900**. Total shortage: **16 units**. Three low-stock items; two sufficient-stock items. Stock value uses selling prices, not inventory acquisition cost.

[Sample input](sample-input.json) · [Expected output](expected-output.json) · [Test evidence](TESTING.md)

## Commercial scope

A foundation for inventory monitoring, not a live stock system. A production version requires validated inputs, inventory integration, scheduled runs, notifications, access controls, failure recovery and monitoring.
