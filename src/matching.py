import csv
from pathlib import Path
DATA = Path(__file__).resolve().parents[1] / 'data'

def load(name):
    with (DATA / name).open(encoding='utf-8-sig', newline='') as f:
        return [{k: (v or '').strip() for k,v in row.items()} for row in csv.DictReader(f)]

def skills(value):
    aliases = {'ms excel':'excel','microsoft excel':'excel','structured query language':'sql','js':'javascript','powerbi':'power bi'}
    return {aliases.get(s.strip().lower(), s.strip().lower()) for s in value.split(';') if s.strip()}

def same(a,b):
    return bool(a and b and a.casefold() == b.casefold())

def eligibility(student, job):
    issues, unknown = [], []
    try:
        year = int(student['graduation_year'])
        for key, check in [('graduation_year_min', lambda n: year >= n), ('graduation_year_max', lambda n: year <= n)]:
            if not job[key]: unknown.append(key)
            elif not check(int(job[key])): issues.append('Graduation year outside listed range')
    except (ValueError, KeyError): unknown.append('Graduation year')
    if same(student['requires_sponsorship'], 'Yes'):
        if same(job['sponsorship'], 'No'): issues.append('Sponsorship unavailable')
        elif not same(job['sponsorship'], 'Yes'): unknown.append('Sponsorship')
    elif not same(student['requires_sponsorship'], 'No'): unknown.append('Sponsorship need')
    return ('Potential conflict: ' + '; '.join(dict.fromkeys(issues)) if issues else 'Not verified: missing criteria' if unknown else 'No conflict in checked mock criteria; not verified')

def rank(student, jobs):
    results=[]
    for job in jobs:
        required=skills(job['skills']); matched=required & skills(student['skills'])
        overlap=len(matched)/len(required) if required else 0
        score=60*overlap+20*same(student['preferred_role'],job['category'])+10*same(student['preferred_location'],job['location'])+10*same(student['preferred_season'],job['season'])
        results.append(dict(job, score=round(score,2), baseline=round(100*overlap,2), matched=', '.join(sorted(matched)), missing=', '.join(sorted(required-matched)) if required else 'Not specified', eligibility=eligibility(student,job)))
    return sorted(results,key=lambda x:(-x['score'],x['internship_id']))
