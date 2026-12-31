"""Original inline vector plates for the interactive market guide."""
import math,random
def art():
 r=random.Random(35)
 pick=r.choice
 def path(d,fill='none',stroke='none',w=1,other=''):
  return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {other}/>'
 def group(s,tr):
  return '<g transform="'+tr+'">'+s+'</g>'
 def use(id,x,y,turn=0,scale=1):
  return f'<use href="#{id}" transform="translate({x} {y}) rotate({turn}) scale({scale})"/>'
 def oval(x,y,rx,ry,fill,rot=0):
  return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" transform="rotate({rot} {x} {y})"/>'
 def sym(i,s):
  return f'<g id="{i}">'+s+'</g>'
 def plate(i,s):
  return f'<symbol id="{i}" viewBox="0 0 320 310" stroke-linejoin="round" stroke-linecap="round">'+s+'</symbol>'
 defs='<svg aria-hidden="true" width="0" height="0" style="position:absolute" xmlns="http://www.w3.org/2000/svg"><defs>'
 defs+='''<pattern id="dotInk" width="4" height="4" patternUnits="userSpaceOnUse"><circle cx="1.2" cy="1.2" r=".64" fill="#28170e" opacity=".35"/></pattern>
 <pattern id="hatch" patternUnits="userSpaceOnUse" width="4" height="4" patternTransform="rotate(32)"><path d="M0 0V4" stroke="#16210e" stroke-width="1.4" opacity=".36"/></pattern>
 <linearGradient id="oilLight"><stop stop-color="#ac4900"/><stop offset=".13" stop-color="#ffae00"/><stop offset=".39" stop-color="#ffe357"/><stop offset=".68" stop-color="#fac11a"/><stop offset=".95" stop-color="#da7101"/><stop offset="1" stop-color="#99450b"/></linearGradient>'''
 leaf='M0 0 Q-52 -60 4 -137 Q59 -66 0 0Z'
 blade=path(leaf,'#56843a','#173f29',1.6)+path('M0 0 Q-52 -60 4 -137 Q-1 -71 0 0','#204b30')+path(leaf,'url(#dotInk)')+path('M0 4 Q-5 -58 4 -132','none','#cede78',2)
 for j in range(10):
  y=-7-10*j;w=round(26*math.sin((j+2)*.235))
  blade+=path(f'M-1 {y}q-{w*.8} -18 -{w} -28 M1 {y-6}q{w*.9} -12 {w} -26','none','#bacc66',.9)
 defs+=sym('leaf',blade)
 # Sunflower with two whorls of ray florets and a phyllotactic seed head.
 sun=path('M154 141 Q185 226 143 286 L154 289 Q195 214 164 141Z','#48712d','#193c26',2)
 sun+=use('leaf',161,254,63,1.03)+use('leaf',158,272,-60,.89)
 for layer in range(2):
  for j in range(22):
   length=r.randint(109,130)-layer*10
   d=f'M-5 -38 Q-30 -88 1 -{length} Q27 -87 6 -40Z'
   fill=pick(['#ffb600','#f59808','#f6a000'] if not layer else ['#ffd427','#ffce12','#ffc52a'])
   petal=path(d,fill,'#a75407',1)+path(f'M-4 -48 Q-16 -82 1 -{length-4} Q-8 -90 3 -48Z','#e97500')
   petal+=path(f'M4 -51 Q12 -82 2 -{length-9} M8 -63Q14 -83 9 -94','none','#fff184',1.4)+path('M-9 -62L0 -89L8 -55Z','url(#hatch)')
   sun+=group(petal,f'translate(150 138) rotate({round(360*j/22+layer*8+r.uniform(-2,2),1)})')
 sun+=oval(150,138,60,60,'#753207')+oval(150,138,55,55,'#3b2516')
 for j in range(415):
  a=j*2.399963;rad=2.8*math.sqrt(j);x=round(150+rad*math.cos(a),1);y=round(138+rad*math.sin(a),1)
  sun+=oval(x,y,1.55,2.35,pick(['#e8a00c','#f5c631','#cd6b00'] if rad>48 else ['#925325','#593414','#c38b3c','#a36b32']),int(math.degrees(a)))
 defs+=plate('sun',sun)
 # Fresh pods, paired leaflets and dry beans.
 bean=path('M-22 2 C-24 -22 11 -27 21 -7 C36 14 6 27 -12 19 Q-23 13 -22 2Z','#f1c866','#5a3816',1.5)+path('M-21 -3 Q-20 18 3 14 Q18 13 23 0 Q25 19 3 21Q-22 24 -21 -3','#cb8730')+path('M-15 -8Q-10 -16 2 -15','none','#fff1aa',4)+path('M-4 -7Q2 -12 10 -5Q5 1 -4 -4Z','#663310')+path('M-20 4 Q-8 20 20 3 Q-2 32 -20 4','url(#dotInk)')
 defs+=sym('soySeed',bean)
 podPath='M-3 0Q-38 13 -28 55 Q-41 86 -26 113 Q-34 152 -5 176 Q6 188 11 211 Q25 180 24 153 Q32 132 18 108 Q35 82 19 55 Q38 22 4 0Z'
 pod=path(podPath,'#649734','#153c24',2)+path('M-4 2 Q-23 25 -18 58 Q-33 78 -17 113 Q-21 155 5 176 L11 203 Q-22 170 -26 118 Q-39 75 -28 55 Q-35 19 -4 2','#b4cf54')
 for j in range(3):
  cy=32+j*53
  pod+=oval(-2,cy,21,25,'#95bb3d')+path(f'M-18 {cy+9} q5 -30 25 -28','none','#d7e781',3)+path(f'M-15 {cy+18}q22 6 32 -20q-1 28 -32 20','#245329')
 pod+=path(podPath,'url(#dotInk)')+path('M5 2 Q32 18 15 54Q29 86 14 109 Q31 147 11 202','none','#183f25',2)
 for j in range(55):
  y=r.randrange(14,164);x=pick([-1,1])*r.randint(15,25);pod+=path(f'M{x} {y}l2 -4','none','#e4df86',.7)
 defs+=sym('pod',pod)
 soy=use('leaf',181,117,-59,1.19)+use('leaf',171,124,40,1.12)+use('leaf',196,100,86,.85)
 soy+=path('M248 23 Q157 58 110 155 M176 74L194 114 M149 99L102 89','none','#214728',8)+path('M248 21Q153 60 110 154','none','#9ab741',2.5)
 soy+=use('pod',120,100,28,.87)+use('pod',188,91,-23,.88)+use('pod',155,80,5,1.02)
 soy+=use('soySeed',80,263,-28,.93)+use('soySeed',203,265,20,1.05)+use('soySeed',244,246,-30,.8)
 defs+=plate('soy',soy)
 # Palm bunch, leaf blades and a section through a fruit.
 palm=''
 for mirror in [-1,1]:
  frond=''
  for j in range(15):
   x=6+j*7;y=int(83*(1-j/15)**2)+38
   frond+=path(f'M{x} {y}q-9 -39 13 -83q-9 53 -6 80Z',pick(['#29613d','#3d7d3f','#688d32']),'#183723',.9)
   frond+=path(f'M{x} {y}q42 -5 63 13q-40 -9 -61 -8Z','#386932','#173d25',.8)
  frond+=path('M0 130Q40 40 132 36','none','#32491c',4)
  palm+=group(frond,f'translate(155 63) scale({mirror*.9} 1)')
 palm+=oval(155,174,110,91,'#342111')
 for i in range(69):
  rad=math.sqrt((68-i)/68);ang=i*2.39996;x=round(155+rad*107*math.cos(ang));y=round(179+rad*88*math.sin(ang))
  fruit=oval(0,0,16,24,'#6c231e')+oval(-1,3,15,21,pick(['#e14917','#fb6118','#bc3213']))+path('M-16 2C-17 -31 14 -35 16 -2Q9 -19 3 -9 Q-4 -20 -16 2','#421d27')+path('M-13 9Q0 23 8 3Q9 24 -7 21Z','#ffab1f')+oval(-7,-6,3,7,'#ffd87d',12)+oval(3,5,12,18,'url(#dotInk)')
  palm+=group(fruit,f'translate({x} {y}) rotate({round(math.degrees(ang)+90)})')
 palm+=group(oval(0,0,34,48,'#57241b')+oval(0,0,32,44,'#fd8b08')+oval(0,0,29,43,'url(#hatch)')+oval(0,3,21,30,'#451f15')+oval(0,4,13,20,'#ffe5a5')+oval(0,6,6,13,'#f9f0cf'), 'translate(235 245) rotate(38)')
 defs+=plate('palm',palm)
 bottle=path('M135 49H185V81C185 110 226 92 226 146V262Q226 282 206 282H114Q94 282 94 262V146C94 92 135 110 135 81Z','#ebe8d1','#302b21',3)
 bottle+=path('M101 141Q101 114 139 105Q162 100 184 108Q219 113 219 141V258Q219 274 201 274H119Q101 274 101 258Z','url(#oilLight)','#804108',1.8)
 bottle+=path('M113 141Q113 119 137 115 M112 153V253','none','#fff5a0',6)
 bottle+=path('M99 161H221V242H99Z','#fff3d3','#402d13',2)+path('M100 169 H221 M100 234H221','none','#d99624',2)
 bottle+='<text x="160" y="222" font-size="60" font-weight="700" text-anchor="middle" fill="#1d3927">?</text>'
 bottle+=path('M128 53V27Q128 22 136 22H184Q192 22 192 27V53Z','#174835','#202d23',2)
 for x in range(132,190,5):bottle+=path(f'M{x} 26v22','none','#729140',1.6)
 for y in (61,68,75,251,258,265):
  x=134 if y<100 else 102;bottle+=path(f'M{x} {y}H{320-x}','none','#884c12',1)
 defs+=plate('bottle',group(bottle,'rotate(9 160 155)'))
 return defs+'</defs></svg>'
