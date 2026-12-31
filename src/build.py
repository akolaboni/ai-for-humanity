from pathlib import Path
import csv,json,re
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
data['breast']=rows('medicine/breast-cancer/marker.csv')
assert [r['periods'] for r in data['breast']]==['Neither period','First period only','Second period only','Both periods']
assert sum(int(r['total']) for r in data['breast'])==312 and sum(int(r['relapse']) for r in data['breast'])==63
data['library']={}
for code,slug in [('BC','breast-cancer'),('CC','colon-cancer'),('EVD','ebola'),('HSV','herpes'),('PCOS','pcos')]:
 folder=p/'medicine'/slug
 claims=rows(folder/'evidence.csv')
 assert claims==[r for r in data['claims'] if r['claim_id'].startswith(code+'-')]
 assert sum('-R' in r['claim_id'] for r in claims)==int(next(a['rounds'] for a in data['activity'] if a['id'].startswith(code+'-')))
 data['library'][code]={'slug':slug,'first':(folder/'research-prompt.md').read_text(),'second':(folder/'verification-prompt.md').read_text(),'question':(folder/'open-questions.md').read_text().splitlines()[2],'corrections':(folder/'corrections.md').read_text()}
# The atlas also uses the notebook's claim review and import controls.
food=p/'food-atlas'
import runpy
botanical_art=runpy.run_path(str(base/'botanicals.py'))['art']()
from decimal import Decimal, ROUND_HALF_UP
oils=dict(prices=rows('food-atlas/oil-prices.csv'),trial=rows('food-atlas/frying-trial.csv'))
assert len(oils['prices'])==len({r['id'] for r in oils['prices']})
for row in oils['prices']:
 assert row['source'].startswith('https://') and int(row['ml'])>0
 expected=(Decimal(row['price_ghs'])*1000/Decimal(row['ml'])).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)
 assert expected==Decimal(row['ghs_per_litre'])
for kind in ['Palm olein','Soybean','Sunflower']:
 assert sorted(int(r['cycle']) for r in oils['trial'] if r['oil']==kind)==[0,16,32,48,60,80]
for r in oils['trial']:
 assert 0<=float(r['ptag_pct'])<=float(r['tpc_pct'])<=100
(food/'oils.html').write_text((base/'oils.html').read_text().replace('BOTANICALS',botanical_art).replace('OIL_DATA',json.dumps(oils).replace('<',r'\u003c')))
atlas=dict(frying=rows('food-atlas/frying.csv'),map=json.loads((food/'regions.json').read_text()),fish=rows('food-atlas/fish.csv'),evidence=rows('food-atlas/evidence.csv'),summary=(food/'findings/accra.md').read_text().strip(),first=(food/'research-prompt.md').read_text(),check=(food/'verification-prompt.md').read_text())
for measure in ['Duration','Replacement','Food','Label']:
 assert sum(int(row['samples']) for row in atlas['frying'] if row['measure']==measure)==20
assert 'Volta' in atlas['map']
assert len(atlas['map'])==16 and len(atlas['fish'])==10
assert all(r['bap_mean']=='ND' or float(r['bap_mean'])<=float(r['pah4_mean']) for r in atlas['fish'])
assert all(r['claim_id'] in atlas['check'] for r in atlas['evidence'])
(food/'index.html').write_text((base/'atlas.html').read_text().replace('ATLAS_DATA',json.dumps(atlas).replace('<',r'\u003c')))
data['claims'].extend(atlas['evidence'])
data['library']['GHA']=dict(area='food-atlas',slug='',name='Ghanaian Food Atlas',first=atlas['first'],second=atlas['check'],question=(food/'open-questions.md').read_text().splitlines()[2].removeprefix('- '),corrections='### Interpretation limits\n\n'+(food/'corrections.md').read_text().split('\n\n')[1])
# Each top-level library keeps its own source register and stable review IDs.
for area in ['rabbit-hole','research-integrity']:
 combined=rows(area+'/evidence.csv')
 collected=[]
 for folder in sorted((p/area).iterdir()):
  if not folder.is_dir(): continue
  claims=rows(folder/'evidence.csv')
  code=claims[0]['claim_id'].split('-')[0]
  assert code not in data['library']
  read=lambda name:(folder/(name+'.md')).read_text()
  lib=dict(area=area,slug=folder.name,name=read('README').splitlines()[0].removeprefix('# '),
           first=read('research-prompt'),second=read('verification-prompt'),
           question=read('open-questions').splitlines()[2],corrections=read('corrections'))
  for i,r in enumerate(claims,1):
   assert r['claim_id']==f'{code}-R{i:02}'
   finding=read(f'findings/round-{i:02}')
   assert r['claim_id'] in lib['second'] and r['observation'] not in lib['first']
   for k in ['observation','limitation','source']:
    assert r[k] in finding and r[k] in lib['second']
  data['library'][code]=lib
  collected.extend(claims)
 assert sorted(collected,key=lambda r:r['claim_id'])==sorted(combined,key=lambda r:r['claim_id'])
 data['claims'].extend(combined)
assert len({c['claim_id'] for c in data['claims']})==len(data['claims'])
# The integrity picture counts audit entries, including checks without errors.
data['auditArt']={}
index=(p/'research-integrity/audit-index.md').read_text()
for key,slug in [('RIC','colon-cancer'),('RIE','ebola'),('RIH','herpes'),('RIP','pcos'),('RIA','notebook')]:
 folder=p/'medicine'/slug if key!='RIA' else p/'research-integrity/notebook'
 text=(folder/'corrections.md').read_text()
 items=[]
 for code,title,target in re.findall(r'^- \[([A-Z]\d+) · (.*?)\]\((.*?)\)',index,re.M):
  if (p/'research-integrity'/target).resolve()!=(folder/'corrections.md').resolve(): continue
  if key=='RIA':
   body=text.split(code+' · ')[1].split(' A0')[0].split('\n')[0]
  else:
   body=text.split('### '+code+' · ')[1].split('\n\n')[1].strip()
  detail,_,source=body.partition(' [Source](')
  items.append(dict(ref=code,title=title,body=detail,source=source.removesuffix(')')))
 assert items
 data['auditArt'][key]=items
ids=[r['ref'] for group in data['auditArt'].values() for r in group]
assert len(set(ids))==len(ids)==index.count('- [')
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

# Avoid collisions between a study detail and a homepage section.
for page in [p/'index.html', *p.glob('common-thread/*/index.html')]:
 html=page.read_text().split('<script>')[0]
 ids=re.findall(r' id="([^"]+)"',html)
 assert len(set(ids))==len(ids),page
