#!/usr/bin/env python3
"""Validate page frontmatter. No third-party deps. Exit 1 on any failure."""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "schema" / "frontmatter.schema.json").read_text())

def parse(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m: return None
    out, dups = {}, []
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, val = line.split(":", 1); k = k.strip()
            if k in out: dups.append(k)
            out[k] = re.split(r"\s+#", val, 1)[0].strip()   # only " #" starts a comment
    if dups: out["__dups__"] = ",".join(dups)
    return out

errors, warns, count = [], [], 0
ids = set(); pages = []
TODAY = datetime.date.today()
MAIN = "--main" in sys.argv   # CI on main: pending_review findings are not allowed
SLACK = datetime.timedelta(days=1)  # tolerate UTC vs local date
interviews = {f.stem.split('-')[0] + '-' + f.stem.split('-')[1] for f in (ROOT/'interviews').glob('int-*.md')}
for tier, rule in S["tiers"].items():
    for p in sorted((ROOT / rule["dir"]).rglob("*.md")):
        if p.name.startswith("_") or p.name.lower() == "readme.md": continue
        count += 1
        rel = p.relative_to(ROOT)
        fm = parse(p.read_text())
        if fm and fm.get("id"):
            if fm["id"] in ids: errors.append(f"{rel}: duplicate id '{fm['id']}'")
            ids.add(fm["id"])
        if fm and fm.get("__dups__"): errors.append(f"{rel}: duplicate frontmatter keys: {fm['__dups__']}")
        pages.append((rel, p.read_text()))
        if fm is None: errors.append(f"{rel}: no frontmatter"); continue
        for f in rule["required"]:
            if not fm.get(f) or fm[f] in ("[]", "TBD"): errors.append(f"{rel}: missing '{f}'")
        if tier == "4":
            tp = S["tier4_provenance"]
            has_i, has_s = bool(fm.get("interview_id")), bool(fm.get("source_run"))
            if has_i == has_s: errors.append(f"{rel}: needs exactly one of interview_id or source_run")
            if fm.get("status") == "pending_review" and not has_s: errors.append(f"{rel}: pending_review is only for agent sweep findings")
            if has_s:
                pend = fm.get("status") == "pending_review"
                for f in tp["sweep_required_at_creation"] + ([] if pend else tp["sweep_required_at_merge"]):
                    if not fm.get(f) or fm[f] in ("[]", "TBD"): errors.append(f"{rel}: sweep finding missing '{f}'")
                if pend:
                    if MAIN: errors.append(f"{rel}: pending_review finding must not be on main")
                    if any(fm.get(f) for f in tp["sweep_required_at_merge"]): errors.append(f"{rel}: pending_review must not carry review fields")
                if fm.get("reviewed_by","").lower().startswith(tuple(tp["reviewer_may_not_start_with"])): errors.append(f"{rel}: reviewed_by must be the human owner, not an agent")
                if fm.get("decision") and fm["decision"] not in tp["decisions"]: errors.append(f"{rel}: bad decision '{fm['decision']}'")
                if fm.get("expires_on"):
                    try:
                        if datetime.date.fromisoformat(fm["expires_on"]) < TODAY: warns.append(f"{rel}: observation expired on {fm['expires_on']}")
                    except ValueError: pass
        if fm.get("tier") != tier: errors.append(f"{rel}: tier should be {tier}")
        if fm.get("status") and fm["status"] not in rule["status"]: errors.append(f"{rel}: bad status '{fm['status']}'")
        if fm.get("claim_type") and fm["claim_type"] not in S["claim_types"]: errors.append(f"{rel}: bad claim_type")
        if fm.get("access") and fm["access"] not in S["access"]: errors.append(f"{rel}: bad access")
        for d in S["date_fields"]:
            if fm.get(d):
                try: datetime.date.fromisoformat(fm[d])
                except ValueError: errors.append(f"{rel}: '{d}' not YYYY-MM-DD")
        if fm.get("owner","").startswith("TBD-"):
            if fm.get("status") == "certified": errors.append(f"{rel}: certified page cannot have a TBD owner")
            else: warns.append(f"{rel}: owner not assigned ({fm['owner']})")
        for d in ("verified_on","stated_on","implemented_on","as_of","reviewed_on"):
            if fm.get(d):
                try:
                    if datetime.date.fromisoformat(fm[d]) > TODAY + SLACK: errors.append(f"{rel}: '{d}' is in the future")
                except ValueError: pass
        if fm.get("interview_id") and fm["interview_id"] not in interviews: errors.append(f"{rel}: interview_id '{fm['interview_id']}' has no file in interviews/")
        impl = S["implementation"]; ifields = impl["optional_fields"]
        present = [f for f in ifields if fm.get(f)]
        if present:
            if tier not in impl["applies_to_tiers"]: errors.append(f"{rel}: implementation fields only allowed on tier 2")
            missing = [f for f in ifields if not fm.get(f)]
            if missing: errors.append(f"{rel}: implementation needs all of {ifields}; missing {missing}")
            if fm.get("implemented_in") and not re.match(impl["implemented_in_pattern"], fm["implemented_in"]): errors.append(f"{rel}: implemented_in must look like databricks:catalog.schema.view")
            if fm.get("status") != impl["requires_status"]: errors.append(f"{rel}: only certified definitions can be implemented")
        if fm.get("status") == "certified" and fm.get("valid_until"):
            try:
                if datetime.date.fromisoformat(fm["valid_until"]) < datetime.date.today(): errors.append(f"{rel}: certified but expired")
            except ValueError: pass
for rel, text in pages:
    for ref in re.findall(r"\[\[([^\]]+)\]\]", text):
        if ref not in ids: warns.append(f"{rel}: unresolved link [[{ref}]]")
DEC = ROOT / "decisions"
if DEC.exists():
    for p in sorted(DEC.glob("D-*.md")):
        count += 1
        rel = p.relative_to(ROOT); text = p.read_text(); fm = parse(text)
        if fm is None: errors.append(f"{rel}: no frontmatter"); continue
        for f in ("id", "title", "status", "decided_by", "date"):
            if not fm.get(f): errors.append(f"{rel}: missing '{f}'")
        if fm.get("status") and fm["status"] not in ("decided", "proposed", "superseded"): errors.append(f"{rel}: bad status '{fm['status']}'")
        if not (fm.get("revisit_on") or fm.get("revisit_when")): errors.append(f"{rel}: needs revisit_on or revisit_when")
        if fm.get("status") == "superseded" and not fm.get("superseded_by"): errors.append(f"{rel}: superseded needs superseded_by")
        for d in ("date", "revisit_on"):
            if fm.get(d):
                try:
                    if datetime.date.fromisoformat(fm[d]) > TODAY + SLACK and d == "date": errors.append(f"{rel}: 'date' is in the future")
                except ValueError: errors.append(f"{rel}: '{d}' not YYYY-MM-DD")
        why = re.search(r"^## Why\s*\n(.+?)(?=^## |\Z)", text, re.M | re.S)
        if not why or len(why.group(1).strip()) < 40: errors.append(f"{rel}: '## Why' section missing or too short")
print(f"checked {count} pages")
for w in warns: print("WARN", w)
for e in errors: print("FAIL", e)
sys.exit(1 if errors else 0)
