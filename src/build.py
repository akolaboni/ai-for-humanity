from pathlib import Path
import csv,json
base=Path(__file__).resolve().parent
p=base.parent
def rows(name):
 with (p/name).open() as f: return list(csv.DictReader(f))
data=dict(studies=rows('studies.csv'),claims=rows('evidence.csv'),counts=rows('measurements.csv'),prompt=(p/'REVIEW-PROMPT.md').read_text())
data.update(metrics=rows('metrics.csv'),activity=rows('activity.csv'))
for row in data['metrics']:
 for key in ['burden','prevalence']:
  assert 0<int(row[key+'_low'])<=int(row[key])<=int(row[key+'_high'])
assert {r['id'] for r in data['metrics']}=={r['id'] for r in data['activity']}
data.update(first=(p/"HERPES-PROMPT.md").read_text(),second=(p/"HERPES-CHECK.md").read_text())
for r in data['studies']:
 if r['total']: assert abs(100*int(r['count'])/int(r['total'])-float(r['percent']))<0.051
 assert any(c['claim_id']==r['claim_id'] and c['source']==r['source'] for c in data['claims'])
for group in ('SPIOMET','Combined pill'):
 assert sum(int(r['percent']) for r in data['studies'] if r['group']==group)==100
assert all(0<=int(r['positive_days'])<=int(r['sampled_days']) for r in data['counts'])
(p/'index.html').write_text((base/'template.html').read_text().replace('DATA_HERE',json.dumps(data).replace('<',r'\u003c')))
