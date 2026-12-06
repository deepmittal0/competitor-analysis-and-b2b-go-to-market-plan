# Competitor Analysis and B2B Go-to-Market Plan

![Project illustration](assets/project-illustration.jpg)

A synthetic four-segment market-sizing and penetration sensitivity model for B2B prioritization.

## Problem and solution
Compare addressable accounts and unit gross profit under 10%, 25% and 50% penetration assumptions. The model exports scenario results for review.

```mermaid
flowchart LR
 A[Segment assumptions] --> B[Validation]
 B --> C[Scenario model]
 C --> D[CSV report]
```

## Quick start
```bash
python market_sizing.py
python -m unittest discover -s tests
```

Output: `reports/market_sizing.csv`. Python 3.11+; standard library only.

## Design decisions and limitations
Penetration is an assumption, not an estimate from customer research. The example excludes acquisition cost, churn and fixed expenses. All data is synthetic. Competitor evidence and a presentation deck remain future additions.
