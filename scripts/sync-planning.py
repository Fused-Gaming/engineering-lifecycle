#!/usr/bin/env python3
"""Validate locally; synchronize existing issues only with explicit --apply."""
import argparse, json, pathlib, re, subprocess
M = json.loads((pathlib.Path(__file__).resolve().parents[1]/"planning/backlog.json").read_text())
R = M["repository"]
BASE = "repos/"+R
def gh(*args, data=None):
    return subprocess.check_output(["gh",*args], input=None if data is None else json.dumps(data), text=True)
def api(path, method="GET", data=None):
    args=["api",path,"--method",method]
    if data is not None: args += ["--input","-"]
    result=gh(*args,data=data)
    return json.loads(result) if result.strip() else None
def pages(path):
    return [item for page in json.loads(gh("api",path,"--paginate","--slurp")) for item in page]
def validate():
    issues=M["issues"]; ids={x["id"]:x for x in issues}; nums={x["number"]:x for x in issues}
    assert len(issues)==len(ids)==len(nums)==32
    assert len(M["milestones"])==6 and len(M["labels"])==21
    labels={x["name"] for x in M["labels"]}
    assigned=set()
    for ms in M["milestones"]:
        for n in [ms["parent"],*ms["children"]]:
            assert n in nums and n not in assigned
            assigned.add(n)
    assert assigned==set(nums)
    for x in issues: assert set(x["plannedLabels"])<=labels
    deps={}
    for x in issues:
        match=re.search(r"^Dependencies: (.*)$",x["body"],re.M)
        assert match, x["id"]
        deps[x["id"]]=re.findall(r"(?:ELP|EPIC)-\d+",match.group(1))
    seen=set(); active=set()
    def visit(k):
        assert k in ids and k not in active, k
        if k in seen: return
        active.add(k)
        for d in deps[k]: visit(d)
        active.remove(k); seen.add(k)
    for k in ids: visit(k)
    print("Validated 6 planned milestones, 21 labels, 32 live issue references and acyclic dependencies.")
def apply(project):
    gh("auth","status")
    repo=api(BASE)
    assert repo["full_name"].lower()==R.lower()
    current={x["number"]:x for x in pages(BASE+"/issues?state=all&per_page=100") if "pull_request" not in x}
    for x in M["issues"]:
        assert x["number"] in current and current[x["number"]]["title"].startswith("["+x["id"]+"]"), x["id"]
    existing={x["name"] for x in pages(BASE+"/labels?per_page=100")}
    for x in M["labels"]:
        if x["name"] not in existing: api(BASE+"/labels","POST",x)
    milestones={x["title"]:x["number"] for x in pages(BASE+"/milestones?state=all&per_page=100")}
    bynum={x["number"]:x for x in M["issues"]}
    for m in M["milestones"]:
        t=m["title"]
        if t not in milestones: milestones[t]=api(BASE+"/milestones","POST",{"title":t})["number"]
        for n in [m["parent"],*m["children"]]:
            issue=current[n]
            if issue.get("milestone") and issue["milestone"]["number"]!=milestones[t]:
                raise RuntimeError("Conflicting milestone on #"+str(n))
            api(BASE+"/issues/"+str(n),"PATCH",{"milestone":milestones[t]})
            api(BASE+"/issues/"+str(n)+"/labels","POST",{"labels":bynum[n]["plannedLabels"]})
        endpoint=BASE+"/issues/"+str(m["parent"])+"/sub_issues"
        linked={x["id"] for x in pages(endpoint+"?per_page=100")}
        for n in m["children"]:
            if current[n]["id"] not in linked: api(endpoint,"POST",{"sub_issue_id":current[n]["id"]})
    if project:
        owner,name=R.split("/")
        boards=json.loads(gh("project","list","--owner",owner,"--limit","100","--format","json"))["projects"]
        matches=[b for b in boards if b["title"]==M["project"]]
        assert len(matches)<=1
        board=matches[0] if matches else json.loads(gh("project","create","--owner",owner,"--title",M["project"],"--format","json"))
        number=str(board["number"])
        gh("project","link",number,"--owner",owner,"--repo",name)
        items=json.loads(gh("project","item-list",number,"--owner",owner,"--limit","100","--format","json"))["items"]
        urls={i.get("content",{}).get("url") for i in items}
        for x in M["issues"]:
            url=current[x["number"]]["html_url"]
            if url not in urls: gh("project","item-add",number,"--owner",owner,"--url",url)
    print("Planning synchronization completed.")
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--apply",action="store_true"); p.add_argument("--project",action="store_true"); a=p.parse_args()
    validate()
    if a.apply: apply(a.project)
    else: print("DRY RUN: no network writes.")
