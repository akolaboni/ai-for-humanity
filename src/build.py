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
data['library']={}
for code,slug in [('CC','colon-cancer'),('EVD','ebola'),('HSV','herpes'),('PCOS','pcos')]:
 folder=p/'medicine'/slug
 claims=rows(folder/'evidence.csv')
 assert claims==[r for r in data['claims'] if r['claim_id'].startswith(code+'-')]
 assert sum('-R' in r['claim_id'] for r in claims)==int(next(a['rounds'] for a in data['activity'] if a['id'].startswith(code+'-')))
 data['library'][code]={'slug':slug,'first':(folder/'research-prompt.md').read_text(),'second':(folder/'verification-prompt.md').read_text(),'question':(folder/'open-questions.md').read_text().splitlines()[2],'corrections':(folder/'corrections.md').read_text()}
assert len({c['claim_id'] for c in data['claims']})==len(data['claims'])
# SVG groups use explicit keys, independent of CSV row order.
def ordered(records,keys,fields):
 lookup={tuple(row[k] for k in fields):row for row in records}
 assert len(lookup)==len(records) and set(keys)==set(lookup)
 return [lookup[k] for k in keys]
data['counts']=ordered(data['counts'],[('88',),('410',)],['participants'])
group_order=['Minimal follow-up','CT scans','CEA blood tests','Both tests','SPIOMET','Combined pill','Ebanga','ZMapp for Ebanga','Inmazeb','ZMapp for Inmazeb']
bins=['0–1 ovulations','2–4 ovulations','5–6 ovulations']
keys=[(g,v) for i,g in enumerate(group_order) for v in (bins if i in (4,5) else ['Repeat surgery aimed at cure' if i<4 else 'Deaths by day 28'])]
data['studies']=ordered(data['studies'],keys,['group','outcome'])
for r in data['studies']:
 if r['total']: assert abs(100*int(r['count'])/int(r['total'])-float(r['percent']))<0.051
 assert any(c['claim_id']==r['claim_id'] and c['source']==r['source'] for c in data['claims'])
for group in ('SPIOMET','Combined pill'):
 assert sum(int(r['percent']) for r in data['studies'] if r['group']==group)==100
assert all(0<=int(r['positive_days'])<=int(r['sampled_days']) for r in data['counts'])
(p/'index.html').write_text((base/'template.html').read_text().replace('DATA_HERE',json.dumps(data).replace('<',r'\u003c')))
