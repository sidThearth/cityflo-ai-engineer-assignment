# Cityflo AI Engineer assignment: on-time MCP server

Run server (stdio MCP, Python 3 stdlib only, no installs):

    python3 server.py

Wire into an MCP client as a stdio server with that command, working
directory set to this folder. Tools: `route_verdicts`, `worst_routes`,
`route_detail`, `data_quality`, `sensitivity`.

Drive it end-to-end and check assertions:

    python3 test_client.py

Saved output: `test_output.json`. Decision record: `DECISION.md`.
Steering ledger: `decisions.jsonl`. Data bundle as downloaded: `data/`,
plus `BRIEF.md`, `HANDOFF.md`, `DATA_GUIDE.md`.
