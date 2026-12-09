# L01 — Café Stock Alert V01

A five-node rule-based workflow that compares stock against a configurable threshold.

**Flow:** Manual Trigger → Inventory Data → Check Stock → Restock Required / Stock Sufficient.

## Run locally

Import [workflow.reconstructed.json](workflow.reconstructed.json) into n8n. Execute manually. Edit the inventory data node to change the stock quantity. The threshold is 10 by default. The condition is strictly less than, so equality counts as sufficient.

## Test record

| Stock | Expected status | Evidence |
|---:|---|---|
| 5 | Restock required | Node output observed |
| 20 | Stock sufficient | False path executed; final output not captured |
| 10 | Stock sufficient | Pending |
| 0 | Restock required | Pending |
| 9 | Restock required | Pending |

The public JSON is reconstructed, not the original export, and needs a local import test. This example uses synthetic inventory and does not send notifications or use an AI model.
