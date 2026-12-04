# Competitor Analysis and B2B Go-To-Market Plan

**Portfolio project #32**  
**Target roles:** Sales  
**Suggested stack:** Excel, PowerPoint

## Status
The runnable example below demonstrates one part of the proposed stack using Python and SQLite.

## Data and security
Use synthetic or authorized data only. Keep API keys in environment variables and do not commit credentials or personal/confidential data.

## Worked example

Rank segments by accessible gross profit. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
segment | potential_profit
Industrial | 7200
Retail | 4800
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)
