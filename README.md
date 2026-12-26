# Cityflo AI Engineer assignment: on-time MCP server

Python 3 stdlib only, no installs.

## Data placement (repo ships without the bundle)

The take-home bundle is Cityflo's data, so it is not republished here.
Download it from the assignment assets URL, then either:

    mkdir -p data && cp /path/to/bundle/trips.csv data/trips.csv

or place `trips.csv` beside `server.py`, or point at it directly:

    CITYFLO_TRIPS_CSV=/path/to/trips.csv python3 server.py

Without it the server fails with that instruction, not a traceback hunt.

## Run

    python3 server.py

Wire into an MCP client as a stdio server with that command, working
directory set to this folder. Tools: `route_verdicts`, `worst_routes`,
`route_detail`, `data_quality`, `robustness`, `verify`, `sensitivity`.

## Verify end-to-end

    python3 test_client.py

Drives the server over JSON-RPC, asserts worst-three, incident rule,
exclusions, leave-one-day-out stability, bootstrap shares and the
reproducibility invariants. Saved output: `test_output.json`.
Decision record: `DECISION.md`. Steering ledger: `decisions.jsonl`.
No rider phone/complaint data is read or emitted; no agent config shared.
