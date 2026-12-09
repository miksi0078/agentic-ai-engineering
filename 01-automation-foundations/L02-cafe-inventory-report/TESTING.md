# Sample acceptance testing

Evidence: learner-provided screenshots of node parameters, output tables and full successful execution, plus original export. Screenshots are not yet published here.

| Check | Observed result |
|---|---|
| Dataset creation | 1 item containing 5 products |
| Split Out | 5 items, original fields retained |
| Multiplication | 500, 5000, 900, 8500, 0 |
| Shortage | 5, 0, 3, 0, 8 |
| Zero stock | Juice: restock required |
| Equality | Pizza: stock sufficient |
| True branch | Chai, Burger, Juice |
| False branch | Coffee, Pizza |
| Output enrichment | Status and priority mapped on both branches |
| End-to-end execution | All 7 nodes green; 3 and 2 items in final branches |

These checks apply to the supplied sample only. Invalid inputs, production load, and reimport of the public JSON remain untested.
