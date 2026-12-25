#!/usr/bin/env python3
"""Read-only, diff-scoped preflight for free-services contributions.

No provider HTTP requests, candidate checkout, candidate code execution,
approval, comments, or merge. A clean preflight is not factual verification.
"""
import argparse
from collections import Counter
from datetime import date
import html
import ipaddress
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

import yaml

REPO = "dereknguyen269/free-services"
MAX_BLOB = 512_000
MAX_PR = 100_000
SHA = re.compile(r"^[0-9a-f]{40}$")
LINK = re.compile(r"\[([^\]\n]+)\]\((https?://[^\s)]+)\)")
URL = re.compile(r"https?://[^\s<>\"')]+")
FIELDS = {
    "service": r"Service",
    "category": r"Category",
    "url": r"URL",
    "sources": r"Pricing\s*/\s*terms URL",
    "limits": r"Free-tier limits",
    "card": r"Card required(?:\s*\([^)]*\))?",
    "type": r"Type(?:\s*\([^)]*\))?",
    "commercial": r"Commercial use allowed(?:\s*\([^)]*\))?",
    "retention": r"Sleep, pause, expiry(?:,? or data-retention behavior)?|Sleep, pause, expiry",
    "date": r"Last verified date(?:\s*\([^)]*\))?",
    "notes": r"Notes\s*/\s*where you hit the wall",
    "sections": r"README and YAML sections changed",
}

class StrictLoader(yaml.SafeLoader):
    pass

def mapping(loader, node):
    result = {}
    for k, v in node.value:
        key = loader.construct_object(k)
        if not isinstance(key, str):
            raise ValueError("Non-string YAML mapping key")
        if key in result:
            raise ValueError("Duplicate YAML mapping key")
        result[key] = loader.construct_object(v)
    return result

StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)

def norm(s):
    return " ".join(unicodedata.normalize("NFKC", str(s)).casefold().split())

def text(s):
    if not isinstance(s, str):
        return ""
    return s.strip()

def safe_url(s):
    """Syntax only. Never resolve, fetch or trust a URL from a PR."""
    if not isinstance(s, str) or any(c.isspace() or ord(c)<32 for c in s):
        return False
    try:
        p = urlsplit(s)
        h = p.hostname
        if p.scheme != "https" or not h or p.username or p.password or p.port not in (None,443):
            return False
        if not re.fullmatch(r"[a-z0-9.-]+", h, re.I) or "." not in h or h.endswith((".local", ".internal", ".localhost", ".test", ".invalid")):
            return False
        try:
            ipaddress.ip_address(h)
            return False
        except ValueError:
            pass
        if len(h) > 253 or any(not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", x, re.I) for x in h.split(".")):
            return False
        return bool(re.search("[a-z]", h.rsplit(".",1)[-1], re.I))
    except (ValueError, TypeError):
        return False

def same_site(a, b):
    a, b = urlsplit(a).hostname or "", urlsplit(b).hostname or ""
    a, b = a.removeprefix("www."), b.removeprefix("www.")
    return a == b or a.endswith("." + b) or b.endswith("." + a)

def valid_date(s, today):
    if not isinstance(s, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return False
    try:
        return date.fromisoformat(s) <= today
    except ValueError:
        return False

def load_yaml(raw):
    if len(raw.encode("utf-8")) > MAX_BLOB:
        raise ValueError("Catalog exceeds size limit")
    # No aliases/anchors (the catalog has none); avoid alias expansion.
    for token in yaml.scan(raw):
        if isinstance(token, (yaml.tokens.AliasToken, yaml.tokens.AnchorToken)):
            raise ValueError("YAML anchors/aliases are not allowed in the catalog")
    d = yaml.load(raw, Loader=StrictLoader)
    if not isinstance(d, dict) or not isinstance(d.get("categories"), list):
        raise ValueError("Catalog must contain a categories list")
    return d

def entries(data):
    result = {}
    categories = set()
    for cat in data["categories"]:
        if not isinstance(cat, dict) or not text(cat.get("id")) or not text(cat.get("name")):
            raise ValueError("Category needs an id and name")
        cid = cat["id"]
        if cid in categories:
            raise ValueError("Duplicate category id")
        categories.add(cid)
        groups = [(None,cat)]
        subgroups = cat.get("subgroups",[])
        if not isinstance(subgroups,list):
            raise ValueError("subgroups must be a list")
        for group in subgroups:
            if not isinstance(group,dict) or not text(group.get("name")):
                raise ValueError("Subgroup needs a name")
            groups.append((group["name"],group))
        if len({norm(g or "") for g,_ in groups}) != len(groups):
            raise ValueError("Duplicate subgroup name")
        for group, node in groups:
            rows = node.get("services",[])
            if not isinstance(rows,list):
                raise ValueError("services must be a list")
            for row in rows:
                if not isinstance(row,dict) or not text(row.get("name")):
                    raise ValueError("Service needs a nonempty name")
                key = (cid,norm(group or ""),norm(row["name"]))
                if key in result:
                    raise ValueError("Duplicate service name within one category/subgroup: "+row["name"][:100])
                result[key] = {"category":cat["name"],"subgroup":group,"data":row}
    return result

def heading_key(s):
    return norm(re.sub(r"^[^\w\$]+","",s)).replace("’","'")

def readme_rows(md, category, subgroup, name):
    # Catalog category headings are level 1; stack headings are not service rows.
    cat = group = ""
    found = []
    for line in md.splitlines():
        m = re.match(r"^(#{1,2})\s+(.*)",line)
        if m:
            if m[1] == "#":
                cat, group = heading_key(m[2]), ""
            else:
                group = heading_key(m[2])
            continue
        if cat != heading_key(category) or (subgroup and group != heading_key(subgroup)):
            continue
        if not line.lstrip().startswith(("|","* ","- ")):
            continue
        for match in LINK.finditer(line):
            if norm(match[1]) == norm(name):
                found.append((line, match[2]))
                break
    return found

def parse_body(body):
    fields = {}
    for key, label in FIELDS.items():
        m = re.search(r"(?im)^\s*(?:[-*]\s*)?(?:\*\*)?(?:"+label+r")(?:\*\*)?\s*:\s*([^\r\n]+)", body)
        fields[key] = m[1].strip() if m else ""
    return fields

def issue(report, level, code, message, service=""):
    report["findings"].append({"level":level,"code":code,"service":service,"message":message})

def review(before, after, readme_before, readme_after, body="", today=None, files=()):
    today = today or date.today()
    report = {"date":today.isoformat(),"files":list(files),"changes":[],"findings":[]}
    try:
        old, new = entries(load_yaml(before)), entries(load_yaml(after))
    except (ValueError, yaml.YAMLError, RecursionError, TypeError) as exc:
        issue(report,"BLOCK","invalid-catalog",str(exc)[:400])
        return report
    fields = parse_body(body)
    report["submitted_claims"] = fields
    changed = {k for k,v in new.items() if old.get(k) != v}
    removed = set(old)-set(new)
    new_name_counts = Counter(k[2] for k in new)
    old_name_counts = Counter(k[2] for k in old)
    new_urls = Counter(new[k]["data"].get("url") for k in new if isinstance(new[k]["data"].get("url"),str))
    old_urls = Counter(old[k]["data"].get("url") for k in old if isinstance(old[k]["data"].get("url"),str))
    sources = [u.rstrip(".,;") for u in URL.findall(fields["sources"])]
    if changed:
        for key,label in FIELDS.items():
            if not fields[key]:
                issue(report,"REVIEW","missing-evidence",f"PR description missing: {key}")
        if not sources or any(not safe_url(u) for u in sources):
            issue(report,"REVIEW","missing-official-source","Provide explicit HTTPS pricing/limits and terms sources; the preflight does not fetch or verify them.")
        if fields["date"] and not valid_date(fields["date"],today):
            issue(report,"BLOCK","invalid-claimed-date","PR verification date must be YYYY-MM-DD and not in the future.")
        if len(changed)>1:
            issue(report,"REVIEW","multiple-services","Multiple changed services; verify each independently, not with one generic source.")
        if re.search(r"(?i)\b(I (?:run|work at|founded|own)|disclosure\s*:|my (?:service|company))\b",body):
            issue(report,"REVIEW","affiliation","Contributor declares or may have a provider affiliation. Independently verify claims; this is not grounds for rejection.")
    for key in sorted(changed):
        e, row = new[key],new[key]["data"]
        name = row["name"]
        previous = old.get(key,{}).get("data")
        report["changes"].append({"kind":"added" if previous is None else "updated","category":e["category"],"subgroup":e["subgroup"],"before":previous,"after":row,"submitted_sources":sources})
        if new_name_counts[key[2]] > max(old_name_counts[key[2]],1) or (isinstance(row.get("url"),str) and new_urls[row["url"]] > max(old_urls[row["url"]],1)):
            issue(report,"REVIEW","possible-duplicate","Name or URL also appears elsewhere in the catalog; confirm a distinct product or category.",name)
        if not safe_url(row.get("url","")):
            issue(report,"BLOCK","invalid-url","Service URL must be a public HTTPS-shaped URL without credentials, IP literal or custom port.",name)
        if not text(row.get("limits")):
            issue(report,"BLOCK","missing-limits","Document actual free-tier limits, not just a marketing claim.",name)
        card = row.get("card")
        if card is None:
            issue(report,"REVIEW","missing-card","Store card requirement in YAML; missing is unknown, not no-card.",name)
        elif type(card) is not bool and card != "varies":
            issue(report,"BLOCK","invalid-card","card must be true, false or varies.",name)
        if row.get("verified") != "⏳" and not valid_date(row.get("verified"),today):
            issue(report,"BLOCK","invalid-date","Use a real non-future YYYY-MM-DD verification date or ⏳.",name)
        elif row.get("verified") == "⏳":
            issue(report,"REVIEW","unverified","Entry is explicitly unverified.",name)
        elif fields["date"] and len(changed)==1 and fields["date"]!=row.get("verified"):
            issue(report,"BLOCK","date-mismatch","PR body and YAML verification dates disagree.",name)
        if len(changed)==1:
            if fields["category"] and norm(fields["category"]) != norm(e["category"]):
                issue(report,"REVIEW","claimed-category","PR body category differs from YAML category.",name)
            if fields["url"] and fields["url"].rstrip("/") != str(row.get("url","")).rstrip("/"):
                issue(report,"REVIEW","claimed-url","PR submission URL differs from YAML URL.",name)
            claim_card=norm(fields["card"])
            if claim_card.startswith("no") and card is True or claim_card.startswith("yes") and card is False:
                issue(report,"BLOCK","claimed-card","PR body and YAML disagree on the card requirement.",name)
            if norm(fields["commercial"]).startswith("unknown"):
                issue(report,"REVIEW","commercial-unknown","Commercial use is not confirmed. Persist the caveat in catalog notes.",name)
        if "free" in row:
            free = text(row["free"])
            if not free or any(c not in "🟢🔵🟡💳😴⚡🏠💰⏳" for c in free):
                issue(report,"BLOCK","invalid-badge","Unrecognized free-tier badge.",name)
            if "💳" in free and card is False:
                issue(report,"BLOCK","card-badge-conflict","Card-required badge conflicts with card: false.",name)
            if "🟢" in free and ("🔵" in free or "🟡" in free):
                issue(report,"REVIEW","mixed-plan","Distinguish recurring free tiers from credits/trials.",name)
        if sources and safe_url(row.get("url","")) and not any(safe_url(u) and same_site(u,row["url"]) for u in sources):
            issue(report,"REVIEW","source-domain","Source is not on the service's host/subdomain; establish provider ownership independently.",name)
        matches = readme_rows(readme_after,e["category"],e["subgroup"],name)
        if not matches:
            issue(report,"BLOCK","missing-readme","No matching service row in the corresponding README category.",name)
        elif len(matches)>1:
            issue(report,"BLOCK","duplicate-readme","More than one matching row in that README category.",name)
        else:
            line,url = matches[0]
            if url.rstrip("/") != str(row.get("url","")).rstrip("/"):
                issue(report,"BLOCK","readme-url-mismatch","README service link differs from YAML URL.",name)
            if line.lstrip().startswith("|"):
                if row.get("verified") and str(row["verified"]) not in line:
                    issue(report,"BLOCK","readme-date-mismatch","README verification date differs from YAML.",name)
                if text(row.get("free")) and row["free"] not in line:
                    issue(report,"REVIEW","readme-badge-mismatch","Compare README plan badges with YAML.",name)
                if card is True and "❌" in line or card is False and ("💳" in line or "✅" in line):
                    issue(report,"REVIEW","readme-card-mismatch","Possible disagreement in card column; inspect actual table semantics.",name)
            if text(row.get("limits")) and norm(row["limits"]) not in norm(line):
                issue(report,"REVIEW","readme-limits-paraphrased","README limits differ in wording; manually check quantitative facts and caveats.",name)
        issue(report,"REVIEW","fact-check-required","Independently verify pricing, quotas, card, commercial terms and sleep/retention against current official sources; a date or matching README is not proof.",name)
    for key in sorted(removed):
        e=old[key];name=e["data"]["name"]
        report["changes"].append({"kind":"removed","category":e["category"],"subgroup":e["subgroup"],"before":e["data"],"after":None})
        if readme_rows(readme_after,e["category"],e["subgroup"],name):
            issue(report,"BLOCK","stale-readme","Removed/moved service still present in old README category.",name)
        issue(report,"REVIEW","removal","Confirm discontinued free tier or rationale and replacement handling.",name)
    if "README.md" in files and not changed and not removed:
        issue(report,"REVIEW","readme-only","README changed without service changes; review factual edits against canonical YAML and official sources.")
    if any(p not in ("README.md","data/services.yaml","README.vi.md","README.zh-CN.md") for p in files):
        issue(report,"REVIEW","other-files","Non-catalog files changed; separate code/security review required.")
    if not changed and not removed and before != after:
        issue(report,"REVIEW","non-service-data","Catalog metadata, stacks or other fields changed; inspect full diff and sources.")
    return report

def git(*args):
    p=subprocess.run(["git",*args],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60)
    return p.stdout

def blob(ref,path):
    obj=ref+":"+path
    if int(git("cat-file","-s",obj))>MAX_BLOB:
        raise ValueError("Blob exceeds size limit: "+path)
    return git("show",obj).decode("utf-8")

def refsha(s):
    if not SHA.fullmatch(s):
        raise ValueError("Expected a full Git SHA")
    return s

def pr_inputs(event):
    p=event["pull_request"]
    if p["base"]["repo"]["full_name"] != REPO:
        raise ValueError("Wrong repository")
    n=p["number"]
    if type(n) is not int or not 0<n<10**9:
        raise ValueError("Invalid PR number")
    base,head=refsha(p["base"]["sha"]),refsha(p["head"]["sha"])
    body=p.get("body") or ""
    if not isinstance(body,str) or len(body)>MAX_PR:
        raise ValueError("Invalid PR body")
    # Fetch the exact PR head via the trusted repository's pull ref; never checkout.
    git("fetch","--no-tags","https://github.com/"+REPO+".git",f"+refs/pull/{n}/head:refs/review/pr-{n}")
    if git("rev-parse",f"refs/review/pr-{n}").decode().strip()!=head:
        raise ValueError("PR changed during fetch; rerun against the new head")
    git("cat-file","-e",base+"^{commit}")
    return base,head,body,n

def md(report):
    def esc(s):
        return html.escape(str(s),quote=False).replace("|","&#124;").replace("[","&#91;").replace("]","&#93;").replace("!","&#33;").replace("\n"," ").replace("\r"," ").replace("`","&#96;")[:600]
    counts=Counter(x["level"] for x in report["findings"])
    out=["# Free-services PR preflight","",f"BLOCK: **{counts['BLOCK']}** · REVIEW: **{counts['REVIEW']}**","",
         "**Not a factual approval.** Official-provider claims require independent review; no automatic approve or merge.","",
         "| Level | Service | Finding |","|---|---|---|"]
    for f in report["findings"]:
        out.append("| "+" | ".join(esc(f[k]) for k in ("level","service","message"))+" |")
    if not report["findings"]:
        out.append("| — | — | No service preflight findings; review any remaining code/docs manually. |")
    out += ["","## Changed services"]+[f"- {esc(c['kind'])}: {esc(c['category'])} / {esc((c.get('after') or c['before'])['name'])}" for c in report["changes"]]
    return "\n".join(out)+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--pr",type=int,help="Public free-services PR number")
    g.add_argument("--event",type=Path,help="GitHub pull_request_target event JSON")
    g.add_argument("--base",help="Local base revision")
    p.add_argument("--head",help="Local head revision, required with --base")
    p.add_argument("--body",type=Path,help="Optional PR body file for local revision mode")
    p.add_argument("--json",type=Path,help="Write machine-readable evidence packet")
    p.add_argument("--markdown",type=Path,help="Write review summary")
    args=p.parse_args()
    try:
        if args.pr is not None or args.event:
            if args.event:
                event=json.loads(args.event.read_text())
            else:
                if not 0<args.pr<10**9:
                    raise ValueError("Invalid PR number")
                req=Request(f"https://api.github.com/repos/{REPO}/pulls/{args.pr}",headers={"User-Agent":"free-services-review","Accept":"application/vnd.github+json"})
                with urlopen(req,timeout=15) as res:
                    raw=res.read(1024*1024+1)
                    if len(raw)>1024*1024:
                        raise ValueError("GitHub PR response too large")
                event={"pull_request":json.loads(raw)}
                git("fetch","--no-tags","https://github.com/"+REPO+".git","main")
            base,head,body,number=pr_inputs(event)
        else:
            if not args.head:
                raise ValueError("--head is required with --base")
            base=refsha(git("rev-parse","--verify","--end-of-options",args.base+"^{commit}").decode().strip())
            head=refsha(git("rev-parse","--verify","--end-of-options",args.head+"^{commit}").decode().strip())
            body=args.body.read_text() if args.body else ""
            number=None
        merge=refsha(git("merge-base",base,head).decode().strip())
        files=git("diff","--name-only","-z",merge,head).decode().strip("\0").split("\0")
        report=review(blob(merge,"data/services.yaml"),blob(head,"data/services.yaml"),blob(merge,"README.md"),blob(head,"README.md"),body,files=[x for x in files if x])
        report.update({"base":base,"merge_base":merge,"head":head,"pr":number})
        try:
            git("diff","--check",merge,head)
        except subprocess.CalledProcessError:
            issue(report,"BLOCK","git-diff-check","git diff --check found whitespace errors.")
        result=md(report)
        if args.json:
            args.json.write_text(json.dumps(report,ensure_ascii=False,indent=2,default=str)+"\n")
        if args.markdown:
            args.markdown.write_text(result)
        print(result)
        return 1 if any(x["level"]=="BLOCK" for x in report["findings"]) else 0
    except (ValueError,KeyError,OSError,subprocess.CalledProcessError,subprocess.TimeoutExpired,UnicodeError) as exc:
        print("Preflight could not complete:",str(exc)[:300],file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
