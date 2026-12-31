#!/usr/bin/env python3
"""Create the public design HTML snapshot from repository JSON. No network or credentials."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((root/path).read_text(encoding="utf-8"))
def many(path):
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted((root/path).glob("*.json")) if p.name!="template.json"]
project=read("data/project.json")
events=many("data/events")
ids={e["id"] for e in events}
assert len(ids)==len(events), "Duplicate event IDs"
by={e["id"]:e for e in events}
for e in events:
    assert not e.get("parent") or e["parent"] in ids, f"Missing parent: {e['id']}"
    seen=set()
    parent=e
    while parent:
        assert parent["id"] not in seen, f"Cyclic lineage: {e['id']}"
        seen.add(parent["id"])
        parent=by.get(parent.get("parent"))
devflow=read("data/development/flow.json")
workstreams=[w for t in devflow["topics"] for w in t["workstreams"]]
assert len({w["id"] for w in workstreams})==len(workstreams), "Duplicate workstream ID"
explicit_ids=[eid for w in workstreams for eid in w["eventIds"]]
assert len(explicit_ids)==len(set(explicit_ids)), "Duplicate event assignment"
assert all(eid in ids for eid in explicit_ids), "Unknown workstream event"
stage_ids={s["id"] for s in project["stages"]}
assert all(w["stage"] in stage_ids for w in workstreams), "Unknown workstream stage"
wnames={w["id"] for w in workstreams}
assert all(not e.get("workstream") or e["workstream"] in wnames for e in events), "Unknown event workstream"
prompts=many("data/prompts")
# Baseline prompt cards represent first versions. Later changes are separate immutable event records.
baseline=[p for p in prompts if p["version"]=="v0.1"]
data={"STAGES":project["stages"],"AGENTS":read("data/agents/roster.json"),"TESTS":project["tests"],"FLOW":project["flow"],"THEMES":project["themes"],"MODULES":read("curriculum/modules.json"),"PROMPTS":baseline,"BASE_EVENTS":events,"DEVFLOW":devflow}
html=(root/"web/index.template.html").read_text(encoding="utf-8")
for key,value in data.items():
    marker="__"+key+"_JSON__"
    assert html.count(marker)==1, "Invalid snapshot marker: "+marker
    safe=json.dumps(value,ensure_ascii=False,indent=2).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    html=html.replace(marker,safe)
(root/"index.html").write_text(html,encoding="utf-8")
print(f"Snapshot generated: {len(events)} events, {len(baseline)} baseline prompts")
