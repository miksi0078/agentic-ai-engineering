# Acceptance checks — sample dataset

Evidence: learner screenshots and supplied original JSON. All nine nodes executed locally; this public copy has not been independently imported.

| Check | Observed result |
|---|---|
| Reuse | Five sample products retained |
| Filter | 3 kept, 2 discarded |
| Sort | Juice, Chai, Burger |
| Limit | Juice, Chai |
| Aggregate | 1 item with 2 records |
| Sum stock value | 14900 |
| Count | 5 |
| Sum shortage | 16 |
| Max | 8500 |
| Average | 2980 after adding missing calculation |
| Branch scope | Summarize receives 5 records |
| End-to-end | 9 green nodes |

Not tested: empty inventory, zero matches, invalid/missing fields, tied ordering guarantees, load and clean-instance import. Screenshots and private teaching materials are not published here.
