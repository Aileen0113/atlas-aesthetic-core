import json
from pathlib import Path
from collections import defaultdict

HERE = Path(__file__).resolve().parent
SEVERITY = {"critical": 3, "major": 2, "minor": 1}
VALUES = {"pass": 1.0, "partial": 0.5, "fail": 0.0}
STATUSES = set(VALUES) | {"na", "unreviewed"}

def load_library():
    return json.loads((HERE / "rules.json").read_text(encoding="utf-8"))

def load_profiles():
    return json.loads((HERE / "profiles.json").read_text(encoding="utf-8"))["profiles"]

def profile(profile_id):
    try:
        return next(p for p in load_profiles() if p["id"] == profile_id)
    except StopIteration:
        raise ValueError(f"Unknown profile: {profile_id}") from None

def check_library(lib=None, profiles=None):
    lib = lib or load_library()
    profiles = profiles or load_profiles()
    dims = {x["id"] for x in lib["dimensions"]}
    sources = {x["id"] for x in lib["sources"]}
    seen = set()
    for r in lib["rules"]:
        if r["id"] in seen:
            raise ValueError(f'Duplicate rule {r["id"]}')
        seen.add(r["id"])
        if r["dimension"] not in dims or r["severity"] not in SEVERITY:
            raise ValueError(f'Invalid rule {r["id"]}')
        if not r["sources"] or not set(r["sources"]) <= sources:
            raise ValueError(f'Invalid sources for {r["id"]}')
        if not all(str(r.get(k, "")).strip() for k in ("criterion", "evidence", "title", "applicability")):
            raise ValueError(f'Incomplete rule {r["id"]}')
    if not lib["rules"] or not dims or set(r["dimension"] for r in lib["rules"]) != dims:
        raise ValueError("Each dimension must contain rules")
    for p in profiles:
        if set(p["weights"]) != dims or any(type(v) is not int or v < 0 for v in p["weights"].values()) or sum(p["weights"].values()) != 100:
            raise ValueError(f'Invalid profile weights: {p["id"]}')
    return {"rules":len(seen),"dimensions":len(dims),"profiles":len(profiles),"sources":len(sources)}

def brief(profile_id, product, audience, goal, constraints=""):
    p=profile(profile_id)
    lib=load_library()
    dims={d["id"]:d["name"] for d in lib["dimensions"]}
    prioritized=sorted(p["weights"], key=lambda k:p["weights"][k],reverse=True)
    return {
        "profile":p["id"],"product":product,"audience":audience,"goal":goal,"constraints":constraints,
        "design_intent":p["intent"],
        "before_build":["确定主任务、情绪与品牌边界，优先现有产品资产。","生成并比较至少两个构图方向，选方向而非固定视觉风格。","制定色彩、字体、间距、尺寸、布局及状态 token；说明动效用途。"],
        "priorities":[{"dimension":k,"name":dims[k],"weight":p["weights"][k],"rules":[r["id"] for r in lib["rules"] if r["dimension"]==k]} for k in prioritized],
        "hard_gates":[{"id":r["id"],"criterion":r["criterion"],"evidence":r["evidence"]} for r in lib["rules"] if r["severity"]=="critical"],
        "handoff":["输出至少两个代表尺寸截图、关键状态截图、可操作原型或代码。","对照证据填写 audit JSON；未知使用 unreviewed。","先处理硬门槛失败，再改善较高权重的维度，最后复查真实渲染。"]
    }

def audit_template(profile_id):
    p=profile(profile_id)
    return {"profile":p["id"],"project":"", "reviewer":"","evidence":[{"rule":r["id"],"status":"unreviewed","evidence":"","notes":""} for r in load_library()["rules"]]}

def score(doc):
    lib=load_library(); p=profile(doc["profile"])
    rules={r["id"]:r for r in lib["rules"]}
    rows=doc.get("evidence", [])
    if not isinstance(rows,list):
        raise ValueError("'evidence' must be a list")
    records={}
    for row in rows:
        if not isinstance(row,dict): raise ValueError("Evidence entry must be an object")
        rid=row.get("rule")
        if rid not in rules: raise ValueError(f"Unknown rule {rid}")
        if rid in records: raise ValueError(f"Duplicate evidence for {rid}")
        status=row.get("status")
        if status not in STATUSES: raise ValueError(f"Invalid status for {rid}")
        ev=row.get("evidence","")
        notes=row.get("notes","")
        if not isinstance(ev,str) or not isinstance(notes,str): raise ValueError(f"Evidence and notes must be strings for {rid}")
        if status!="unreviewed" and not ev.strip(): raise ValueError(f"Evidence is required for assessed rule {rid}")
        if status=="na" and not notes.strip(): raise ValueError(f"N/A requires applicability justification for {rid}")
        records[rid]=row
    totals=defaultdict(lambda: {"earned":0.0,"assessed_weight":0,"applicable_weight":0,"rules":0,"assessed":0,"na":0})
    critical_failed=[]; critical_pending=[]; unreviewed=[]; improvements=[]; na=[]
    for rid,r in rules.items():
        status=records.get(rid,{}).get("status","unreviewed")
        dim=r["dimension"]; weight=SEVERITY[r["severity"]]; t=totals[dim]; t["rules"]+=1
        if status=="na":
            t["na"]+=1
            na.append({"rule":rid,"notes":records[rid]["notes"]})
            continue
        t["applicable_weight"]+=weight
        if status=="unreviewed":
            unreviewed.append(rid)
            if r["severity"]=="critical": critical_pending.append(rid)
            continue
        t["assessed"]+=1; t["assessed_weight"]+=weight
        t["earned"]+=weight*VALUES[status]
        if status!="pass":
            improvements.append({"rule":rid,"status":status,"severity":r["severity"],"priority":p["weights"][dim]*weight*(1-VALUES[status]),"criterion":r["criterion"]})
            if r["severity"]=="critical": critical_failed.append(rid)
    dimensions=[]; earned=0; reviewed_weight=0; applicable_weight=0
    for dim,w in p["weights"].items():
        t=totals[dim]
        if t["applicable_weight"]:
            applicable_weight+=w
            reviewed_weight+=w*t["assessed_weight"]/t["applicable_weight"]
            earned+=w*t["earned"]/t["applicable_weight"]
        dimensions.append({"id":dim,"profile_weight":w,"score":round(100*t["earned"]/t["assessed_weight"],1) if t["assessed_weight"] else None,
           "coverage":round(100*t["assessed_weight"]/t["applicable_weight"],1) if t["applicable_weight"] else None,"assessed":t["assessed"],"na":t["na"]})
    normalized=round(100*earned/reviewed_weight,1) if reviewed_weight else None
    coverage=round(100*reviewed_weight/applicable_weight,1) if applicable_weight else 0
    if critical_failed: result="blocked"
    elif critical_pending or unreviewed or not reviewed_weight or any(d["coverage"] is None and d["profile_weight"]>0 for d in dimensions): result="needs_evidence"
    elif normalized<80: result="needs_improvement"
    else: result="review_pass"
    return {"profile":p["id"],"project":doc.get("project",""),"result":result,"score":normalized,"coverage":coverage,"hard_gate_failures":critical_failed,"hard_gate_pending":critical_pending,
            "unreviewed":unreviewed,"not_applicable":na,"dimensions":dimensions,"improvements":sorted(improvements,key=lambda i:(i["severity"]=="critical",i["priority"]),reverse=True),
            "notice":"依据人工/AI 提供的证据评分；不是自动识别 UI、性能、法律或 WCAG 的认证。N/A 与证据仍需审阅。"}
