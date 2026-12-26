#!/usr/bin/env python3
"""Drive server.py end-to-end over JSON-RPC stdio and assert key answers."""
import json, subprocess, sys

proc = subprocess.Popen([sys.executable, "server.py"], stdin=subprocess.PIPE,
                        stdout=subprocess.PIPE, text=True)
def rpc(mid, method, params=None):
    proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": mid,
                                 "method": method, "params": params or {}}) + "\n")
    proc.stdin.flush()
    return json.loads(proc.stdout.readline())

out = []
init = rpc(1, "initialize"); out.append(init)
assert init["result"]["serverInfo"]["name"] == "cityflo-ontime"
tools = rpc(2, "tools/list"); out.append(tools)
names = [t["name"] for t in tools["result"]["tools"]]
assert names == ["route_verdicts", "worst_routes", "route_detail",
                 "data_quality", "sensitivity"], names

def call(mid, name, args=None):
    resp = rpc(mid, "tools/call", {"name": name, "arguments": args or {}})
    assert resp["result"]["isError"] is False, resp
    return json.loads(resp["result"]["content"][0]["text"])

verdicts = call(3, "route_verdicts")
assert verdicts["worst_three"] == ["R-33", "R-26", "R-37"], verdicts["worst_three"]
assert len(verdicts["routes"]) == 40
worst = call(4, "worst_routes", {"limit": 3})
assert [r["route"] for r in worst["worst"]] == ["R-33", "R-26", "R-37"]
r14 = call(5, "route_detail", {"route": "R-14"})
assert r14["median_min"] == 0 and r14["verdict"] == "On time", r14
r35 = call(6, "route_detail", {"route": "R-35"})
assert r35["verdict"].startswith("Incident day"), r35
dq = call(7, "data_quality")
assert dq["excluded"] == {"unparseable_arrival": 24, "impossible_runtime": 18}, dq
assert dq["tz_corrected"] == ["T1-02864"], dq
sens = call(8, "sensitivity")
assert sens["export"]["R-14"]["median_min"] == 8, sens
assert sens["flat"]["R-27"]["median_min"] == 5, sens
bad = rpc(9, "tools/call", {"name": "route_detail",
                            "arguments": {"route": "R-99"}})
assert bad["result"]["isError"] is True
proc.stdin.close(); proc.wait(timeout=10)

summary = {"tools": names, "worst_three": verdicts["worst_three"],
           "excluded": dq["excluded"], "tz_corrected": dq["tz_corrected"],
           "r14_primary": r14, "r35": r35, "sensitivity": sens,
           "assertions": "all passed"}
print(json.dumps(summary, indent=2))
