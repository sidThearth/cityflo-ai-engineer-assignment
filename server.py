#!/usr/bin/env python3
"""Small MCP server (stdio, JSON-RPC 2.0, stdlib only) for Priya's question."""
import json, sys
import analysis

TOOLS = [
    {"name": "route_verdicts",
     "description": "One verdict per route with median, trimmed mean, CI, p90, shares, daily medians, worst three.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "worst_routes",
     "description": "Ranked persistently-late routes (trimmed mean, median and day-consistency gated).",
     "inputSchema": {"type": "object", "properties": {
         "limit": {"type": "integer", "default": 3}}}},
    {"name": "route_detail",
     "description": "Stats for one route, e.g. R-33.",
     "inputSchema": {"type": "object", "properties": {
         "route": {"type": "string"}}, "required": ["route"]}},
    {"name": "data_quality",
     "description": "Excluded/corrected row counts with example trip ids.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "robustness",
     "description": "Leave-one-day-out top4, bootstrap top-three stability, Late-gate threshold sweep. Debrief/fresh-slice defence.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "verify",
     "description": "Reproducibility invariants: rows accounted, route count, worst three, incident routes, no private fields.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "sensitivity",
     "description": "R-14/R-27/R-33/R-35 under primary (REC-114 delta), export, and flat revised bases.",
     "inputSchema": {"type": "object", "properties": {}}},
]

def call_tool(name, args):
    if name == "route_verdicts":
        return analysis.verdicts()
    if name == "worst_routes":
        v = analysis.verdicts()
        late = [r for r in v["routes"] if r["verdict"] == "Late"]
        return {"worst": late[: int(args.get("limit", 3))],
                "incident_day_not_ranked": [r for r in v["routes"]
                                            if r["route"] == "R-35"]}
    if name == "route_detail":
        v = analysis.verdicts()
        match = [r for r in v["routes"] if r["route"] == args.get("route")]
        if not match:
            raise ValueError(f"unknown route {args.get('route')!r}")
        return match[0]
    if name == "data_quality":
        return analysis.data_quality()
    if name == "robustness":
        return analysis.robustness()
    if name == "verify":
        return analysis.verify()
    if name == "sensitivity":
        return analysis.sensitivity()
    raise ValueError(f"unknown tool {name!r}")

def handle(msg):
    method, mid = msg.get("method"), msg.get("id")
    if method == "initialize":
        result = {"protocolVersion": "2024-11-05",
                  "capabilities": {"tools": {}},
                  "serverInfo": {"name": "cityflo-ontime", "version": "1.0.0"}}
    elif method == "notifications/initialized":
        return None
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        params = msg.get("params", {})
        try:
            payload = call_tool(params.get("name"), params.get("arguments") or {})
            result = {"content": [{"type": "text",
                                   "text": json.dumps(payload, indent=2)}],
                      "isError": False}
        except Exception as exc:  # surfaced to client, not swallowed
            result = {"content": [{"type": "text", "text": str(exc)}],
                      "isError": True}
    else:
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": -32601, "message": f"unknown method {method}"}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        response = handle(json.loads(line))
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()

if __name__ == "__main__":
    main()
