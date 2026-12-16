#!/usr/bin/env python3
"""Sync existing ELP issue estimates to Project 12 via authenticated gh CLI.
Dry-run by default. No issue body, status, assignee, or milestone changes.
Requires existing date and iteration fields. Existing conflicting values are
preserved unless --overwrite is explicitly supplied. Multi-sprint issues use
start-date iteration; epics and bootstrap get dates only.
"""
import argparse
import datetime as dt
import json
import hashlib
import os
import re
import subprocess
import sys


class SyncError(RuntimeError):
    pass

OWNER = 'Fused-Gaming'
REPO = OWNER + '/engineering-lifecycle'
NUMBER = 12
QUERY = '''query($owner:String!, $number:Int!, $cursor:String) {
 organization(login:$owner) { projectV2(number:$number) {
 id title
 fields(first:100) { pageInfo { hasNextPage } nodes {
 ... on ProjectV2Field { id name dataType }
 ... on ProjectV2IterationField { id name dataType configuration {
 iterations { id title startDate duration }
 completedIterations { id title startDate duration }
 } }
 ... on ProjectV2SingleSelectField { id name dataType }
 } }
 items(first:50, after:$cursor) { pageInfo { hasNextPage endCursor } nodes {
 id isArchived content { ... on Issue { number url repository { nameWithOwner } } }
 fieldValues(first:100) { pageInfo { hasNextPage } nodes {
 ... on ProjectV2ItemFieldDateValue { date field { ... on ProjectV2Field { id } } }
 ... on ProjectV2ItemFieldIterationValue { iterationId field { ... on ProjectV2IterationField { id } } }
 } }
 } }
 } } }'''


def gh(*args):
    try:
        result = subprocess.run(['gh', *args], text=True, capture_output=True, check=True,
                                timeout=60, env={**os.environ, 'GH_HOST': 'github.com', 'GH_PROMPT_DISABLED': '1'})
        return json.loads(result.stdout)
    except (OSError, subprocess.SubprocessError, ValueError):
        raise SyncError('GitHub CLI request failed; check authentication and permissions') from None


def project():
    cursor = None
    items = []
    seen = set()
    for _ in range(100):
        args = ['api','graphql','-f',f'query={QUERY}','-f',f'owner={OWNER}','-F',f'number={NUMBER}']
        if cursor: args += ['-f', f'cursor={cursor}']
        result = gh(*args)
        if result.get('errors'): raise SyncError('GitHub GraphQL request rejected')
        p = result['data']['organization']['projectV2']
        if not p or p['fields']['pageInfo']['hasNextPage']:
            raise ValueError('Project unavailable or field pagination required')
        items.extend(p['items']['nodes'])
        page = p['items']['pageInfo']
        if not page['hasNextPage']: return p, items
        cursor = page['endCursor']
        if not cursor or cursor in seen: raise SyncError('Invalid project pagination')
        seen.add(cursor)
    raise SyncError('Project pagination limit reached')


def parse_issue(issue):
    body = issue['body'] or ''
    blocks = re.findall(r'<!-- elp-estimate:start -->(.*?)<!-- elp-estimate:end -->', body, re.S)
    if len(blocks) != 1: raise ValueError(f"#{issue['number']}: expected one estimate block")
    dates = []
    for key in ('start','target'):
        matches = re.findall(rf'^- Estimated {key}: (\d{{4}}-\d{{2}}-\d{{2}})\s*$', blocks[0], re.M)
        if len(matches) != 1: raise ValueError(f"#{issue['number']}: missing/ambiguous {key}")
        dates.append(dt.date.fromisoformat(matches[0]))
    if dates[0] > dates[1]: raise ValueError(f"#{issue['number']}: reversed dates")
    return dates


def field(p, name, kind):
    found = [f for f in p['fields']['nodes'] if f and f.get('name') == name and f.get('dataType') == kind]
    if len(found) != 1: raise ValueError(f'Expected one {kind} field named {name!r}; create it or specify its actual name')
    return found[0]


def iteration_for(f, start):
    config = f['configuration']
    found = [i for i in config['iterations'] + config['completedIterations']
             if dt.date.fromisoformat(i['startDate']) <= start < dt.date.fromisoformat(i['startDate']) + dt.timedelta(days=i['duration'])]
    if len(found) != 1: raise ValueError(f'No unique configured iteration covering {start}; configure sprint dates first')
    return found[0]['id']


def plan(issues, p, items, a):
    """Pure preflight: no network or writes; fail closed on conflicts."""
    if not issues or len(issues) >= 1000: raise ValueError('Empty issue list or issue limit reached')
    if any(type(i['number']) is not int or i['number'] < 1 for i in issues): raise ValueError('Invalid issue number')
    if len({i['number'] for i in issues}) != len(issues): raise ValueError('Duplicate issue numbers')
    sf = field(p,a.start_field,'DATE'); tf = field(p,a.target_field,'DATE'); it = field(p,a.iteration_field,'ITERATION')
    if sf['id'] == tf['id']: raise ValueError('Start and target fields must differ')
    bynum = {}
    for item in items:
        c = item.get('content') or {}
        if c.get('repository',{}).get('nameWithOwner','').lower() != REPO.lower(): continue
        n = c['number']
        if n in bynum: raise ValueError(f'Duplicate project item for #{n}')
        bynum[n] = item
    plans = []
    conflicts = []
    for issue in sorted(issues,key=lambda x:x['number']):
        n = issue['number']; start,end = parse_issue(issue); item = bynum.get(n)
        if item is not None and (item.get('isArchived') is not False or not item.get('id')): raise ValueError(f'#{n} archived in project; review manually')
        want = [(sf['id'],'date',str(start)),(tf['id'],'date',str(end))]
        if re.match(r'^\[ELP-\d+\]',issue['title']):
            want.append((it['id'],'iteration-id',iteration_for(it,start)))
        current = {}
        if item:
            fv = item['fieldValues']
            if fv['pageInfo']['hasNextPage']: raise ValueError(f'#{n} field pagination required')
            for v in fv['nodes']:
                if v and v.get('field',{}).get('id'):
                    current[v['field']['id']] = v.get('date') or v.get('iterationId')
        changes = []
        for fid,kind,value in want:
            old = current.get(fid)
            if old == value: continue
            if old is not None and not a.overwrite:
                conflicts.append(f'#{n} {kind}: existing {old}, planned {value}')
            else: changes.append((fid,kind,value))
        plans.append((issue,item,changes))
    if conflicts: raise ValueError('Conflicting existing values; review before using --overwrite:\n'+'\n'.join(conflicts))
    return plans


def issue_snapshot():
    return sorted(gh('issue','list','--repo',REPO,'--state','open','--limit','1000','--json','number,title,body'),
                  key=lambda issue: issue['number'])


def approval_digest(issues, p, items, a):
    """Bind approval to the target, exact remote snapshot and selected options."""
    payload = dict(repository=REPO, project=NUMBER, issues=issues, board=p, items=items,
                   start=a.start_field, target=a.target_field, iteration=a.iteration_field,
                   overwrite=a.overwrite)
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument('--apply', action='store_true')
    a.add_argument('--approve-plan', help='Exact SHA-256 printed by a separately reviewed dry run')
    a.add_argument('--overwrite', action='store_true', help='Replace conflicting existing dates/iterations')
    a.add_argument('--start-field', default='Start date')
    a.add_argument('--target-field', default='Target date')
    a.add_argument('--iteration-field', default='Sprint')
    a = a.parse_args()
    if a.apply != bool(a.approve_plan):
        raise SyncError('--apply requires --approve-plan from a reviewed dry run; use both or neither')
    issues = issue_snapshot()
    p, items = project()
    plans = plan(issues, p, items, a)
    print(f"Project {NUMBER}: {len(issues)} open issues")
    for issue,item,changes in plans:
        start,end = parse_issue(issue)
        print(f"#{issue['number']:02d} {start} -> {end}: {len(changes)} field change(s)" + ('; add to board' if not item else ''))
    print(f"Plan: {sum(i is None for _,i,_ in plans)} items to add; {sum(len(c) for _,_,c in plans)} field writes")
    digest = approval_digest(issues, p, items, a)
    print(f'Plan SHA-256: {digest}')
    if not a.apply:
        print('DRY RUN: no changes made'); return
    if a.approve_plan != digest:
        raise SyncError('Approved plan no longer matches; review a fresh dry run')
    if issue_snapshot() != issues:
        raise SyncError('Issue estimates changed since preflight; review a fresh dry run')
    # GitHub has no field compare-and-set. Recheck immediately before writes, and run in a quiet period.
    if project() != (p, items): raise SyncError('Project changed since preflight; re-run dry run')
    for issue,item,changes in plans:
        if not item:
            item = gh('project','item-add',str(NUMBER),'--owner',OWNER,'--url',f"https://github.com/{REPO}/issues/{issue['number']}",'--format','json')
        for fid,kind,value in changes:
            # gh item-edit has no guaranteed JSON output. Suppress raw API errors and secrets.
            try:
                subprocess.run(['gh','project','item-edit','--id',item['id'],'--project-id',p['id'],'--field-id',fid,'--'+kind,value],text=True,capture_output=True,check=True,timeout=60,
                               env={**os.environ, 'GH_HOST': 'github.com', 'GH_PROMPT_DISABLED': '1'})
            except (OSError,subprocess.SubprocessError):
                raise SyncError('Field write failed; partial writes may exist. Re-run dry run.') from None
    verified, verified_items = project()
    if issue_snapshot() != issues: raise SyncError('Issues changed during synchronization; review partial writes')
    if verified['id'] != p['id']: raise SyncError('Project changed during synchronization')
    remaining = plan(issues, verified, verified_items, a)
    if any(item is None or changes for _,item,changes in remaining):
        raise SyncError('Read-back mismatch; re-run dry run')
    print('Verified: all planned issue dates and task iterations match.')

if __name__ == '__main__':
    try: main()
    except (ValueError, KeyError, OSError, SyncError) as e:
        print(f'Stopped: {e}',file=sys.stderr); sys.exit(1)
