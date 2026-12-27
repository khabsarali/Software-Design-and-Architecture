"""Build the same activity model as SVG and editable diagrams.net XML."""
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement as add, ElementTree
from html import escape
from collections import Counter

out = Path(__file__).parent
W,H = 1820,2600
ink,teal,blue = '#163351','#076D66','#345B99'
svg = Element('svg', xmlns='http://www.w3.org/2000/svg', width=str(W), height=str(H),viewBox=f'0 0 {W} {H}')
add(svg,'title').text='Final-year project proposal evaluation and approval'
marker=add(add(svg,'defs'),'marker',id='arrow',markerWidth='7',markerHeight='7',refX='6',refY='3',orient='auto')
add(marker,'path',d='M0 0 L6 3 L0 6 Z',fill=ink)
file=Element('mxfile',host='app.diagrams.net')
model=add(add(file,'diagram',name='FYP approval'),'mxGraphModel',pageWidth=str(W),pageHeight=str(H),grid='0')
root=add(model,'root')
add(root,'mxCell',id='0')
add(root,'mxCell',id='1',parent='0')
nodes={}
edges=[]

def box(key,x,y,w,h,label='',kind='rect',fill='none',border='none',color=ink,size=16,bold=False):
    left,top=x-w/2,y-h/2
    shape={'round':'rounded=1;arcSize=28','diamond':'rhombus','dot':'ellipse'}.get(kind,'rounded=0')
    style=f'{shape};whiteSpace=wrap;html=1;fillColor={fill};strokeColor={border};strokeWidth=2;fontSize={size};fontColor={color};fontStyle={int(bold)};'
    c=add(root,'mxCell',id=key,vertex='1',parent='1',style=style,value=escape(label).replace('|','<br>'))
    add(c,'mxGeometry',x=str(left),y=str(top),width=str(w),height=str(h),attrib={'as':'geometry'})
    attrs=dict(fill=fill,stroke=border,**{'stroke-width':'2'})
    if kind=='diamond':
        add(svg,'polygon',points=f'{left},{y} {x},{top} {left+w},{y} {x},{top+h}',**attrs)
    elif kind=='dot':
        add(svg,'circle',cx=str(x),cy=str(y),r=str(w/2),**attrs)
    else:
        add(svg,'rect',x=str(left),y=str(top),width=str(w),height=str(h),rx='11' if kind=='round' else '0',**attrs)
    if label:
        lines=label.split('|')
        for i,line in enumerate(lines):
            add(svg,'text',x=str(x),y=str(y+size*.34+(i-(len(lines)-1)/2)*(size+3)),fill=color,
                **{'text-anchor':'middle','font-family':'Liberation Sans, Arial, sans-serif','font-size':str(size),'font-weight':'bold' if bold else 'normal'}).text=line
    nodes[key]=(x,y,w,h)

box('paper',910,1300,W,H,fill='white')
box('heading',910,37,W,74,'Final-year project proposal evaluation and approval',fill=ink,color='white',size=30,bold=True)
box('byline',910,92,W,36,'SEC-532     /     Software Design & Architecture                                      Khawaja Absar Ali     •     2025-SE-31',fill='#DCE8F4',bold=True)
S,M,C,T,R,P,F=140,400,660,920,1160,1420,1680
lanes=[(S,260,'Student Group'),(M,260,'FYP Management System'),(C,260,'FYP Coordinator'),(1040,500,'Evaluators'),(P,260,'Proposed Supervisor'),(F,260,'FYP Committee')]
for i,(x,w,title) in enumerate(lanes):
    box('lane'+str(i),x,1350,w,2480,fill=['#F6FAFE','#EFF8F7'][i%2],border='#C6D5E1')
    box('role'+str(i),x,135,w,50,title,fill=[blue,teal][i%2],color='white',size=18,bold=True)

# These unconnected notes describe data and rules, not additional actions.
for n,(y,heading,body) in enumerate([
    (280,'Submission checklist','Title, problem statement, objectives, methodology, group details,|preferred supervisor and required documents.'),
    (435,'Independent reviews','Technical review covers the problem, objectives, methods, tools and expected outcome.|Research review covers literature, references, the research gap and ethics.'),
    (590,'Decision rule','Each report recommends Accept, Minor Revision or Major Revision.|A major revision takes priority. Only two Accept reports allow assignment.'),
    (745,'Reading the diagram','A diamond with multiple incoming arrows merges alternatives. A diamond with|multiple exits selects one guarded path. The two solid bars fork and join parallel work.')
]):
    box('note'+str(n),1300,y,840,130,fill='white',border='#C6D5E1')
    box('topic'+str(n),1300,y-32,790,32,heading,color=teal,size=20,bold=True)
    box('body'+str(n),1300,y+18,800,55,body,size=17)

def action(key,x,y,label):
    box(key,x,y,210,60,label,'round','white',teal if x in (M,T,R) else blue,bold=True)
def diamond(key,x,y):
    box(key,x,y,44,36,kind='diamond',fill='#FFEDBF',border='#97560B')
def final(key,x,y):
    box(key,x,y,32,32,kind='dot',fill='white',border=ink)
    box(key+'Core',x,y,20,20,kind='dot',fill=ink)
def link(a,b,*via,guard=None):
    edges.append((a,b,via,guard))
def chain(*keys):
    for a,b in zip(keys,keys[1:]): link(a,b)

box('start',S,195,24,24,kind='dot',fill=ink)
action('submit',S,260,'Submit proposal|and documents')
diamond('intake',M,260)
action('record',M,335,'Record submission')
action('check',M,420,'Check required fields|and documents')
diamond('complete',M,490)
chain('start','submit','intake','record','check','complete')
action('missing',S,350,'Correct omissions|and resubmit')
action('list',M,565,'List deficiencies|and return proposal')
link('complete','list',guard=('incomplete',467,520))
link('list','missing',(S,565))
link('missing','intake',(256,350),(256,216),(400,216))
diamond('screen',C,490)
link('complete','screen',guard=('complete',530,490))
action('scope',C,565,'Check academic scope')
diamond('inScope',C,640)
chain('screen','scope','inScope')
action('decline',M,640,'Record reason and|notify group of decline')
link('inScope','decline',guard=('outside scope',570,620))
final('rejected',M,697)
link('decline','rejected')
action('title',C,730,'Compare title with|registered projects')
link('inScope','title',guard=('in scope',710,678))
diamond('distinct',C,830)
link('title','distinct')
action('rename',S,830,'Revise title and|resubmit for screening')
link('distinct','rename',guard=('possible duplicate',404,830))
link('rename','screen',(140,785),(780,785),(780,490))
diamond('round',M,895)
link('distinct','round',(660,895),guard=('distinct',710,860))
action('send',M,970,'Send proposal to|both evaluators')
link('round','send')
for key,y in [('fork',970),('join',1220)]:
    box(key,1040,y,360,10,fill=ink)
link('send','fork')
for x,k,label in [(T,'technical','Assess technical|feasibility'),(R,'research','Assess research|quality and ethics')]:
    action(k,x,1050,label)
    action(k+'Report',x,1140,'Submit '+k+'|report and decision')
    chain('fork',k,k+'Report','join')
action('combine',M,1220,'Combine reports and|share feedback')
chain('join','combine')
diamond('result',M,1320)
link('combine','result')
action('major',S,1240,'Make major revisions|using both reports')
action('minor',S,1400,'Make minor revisions|using review comments')
link('result','major',(275,1320),(275,1240),guard=('any major',323,1320))
link('result','minor',(400,1400),guard=('no major and ≥1 minor',352,1420))
diamond('revised',S,1320)
chain('major','revised')
link('minor','revised')
action('resubmit',S,1100,'Resubmit revised|proposal')
link('revised','resubmit',(29,1320),(29,1100))
diamond('repeat',S,895)
chain('resubmit','repeat','round')
diamond('assigned',C,1320)
link('result','assigned',guard=('both accept',530,1320))
action('workload',C,1420,'Check preferred faculty|availability and load')
link('assigned','workload',guard=('unassigned',720,1364))
diamond('eligible',C,1500)
link('workload','eligible')
diamond('retry',C,1590)
link('eligible','retry',guard=('else',702,1545))
action('alternate',C,1670,'Select another eligible|approved supervisor')
diamond('offer',C,1750)
chain('retry','alternate','offer')
link('eligible','offer',(355,1500),(355,1750),guard=('available and below limit',474,1500))
action('invite',C,1830,'Send proposal to|selected supervisor')
action('consider',P,1830,'Review assignment')
diamond('accept',P,1920)
chain('offer','invite','consider','accept')
link('accept','retry',(1538,1920),(1538,1590),guard=('decline',1170,1590))
diamond('ready',P,2000)
link('accept','ready',guard=('accept',1470,1960))
link('assigned','ready',(1570,1320),(1570,2000),guard=('supervisor retained',1150,1320))
action('forward',M,2080,'Submit for final|committee approval')
diamond('review',1520,2080)
action('verify',F,2160,'Verify reports, revisions|and supervisor')
diamond('approve',F,2250)
link('ready','forward',(400,2000))
link('forward','review')
link('review','verify',(1680,2080))
link('verify','approve')
action('changes',S,2250,'Make requested changes|and resubmit')
link('approve','changes',guard=('changes requested',1200,2250))
diamond('route',M,2150)
link('changes','route',(140,2150))
link('route','review',(1520,2150),guard=('committee review only',1000,2150))
link('route','repeat',(400,2116),(19,2116),(19,895),guard=('evaluation required',148,2116))
action('id',M,2340,'Assign official FYP ID')
link('approve','id',(1680,2340),guard=('approved',1560,2340))
action('register',M,2420,'Register project and|update department record')
action('notify',M,2500,'Notify student group|and supervisor')
final('success',M,2560)
chain('id','register','notify','success')

def port(key,other):
    x,y,w,h=nodes[key]
    u,v=other
    if x in (T,R) and u==1040: u=x
    if key in ('fork','join') and u in (T,R):
        return u,y+h/2*(1 if v>y else -1)
    assert x==u or y==v,(key,other)
    return (x,y+h/2*(1 if v>y else -1)) if x==u else (x+w/2*(1 if u>x else -1),y)

def anchor(key,p,prefix):
    x,y,w,h=nodes[key]
    return f'{prefix}X={.5+(p[0]-x)/w};{prefix}Y={.5+(p[1]-y)/h};{prefix}Perimeter=0;'

incoming=Counter()
outgoing=Counter()
for i,(a,b,via,guard) in enumerate(edges):
    incoming[b]+=1
    outgoing[a]+=1
    start=port(a,via[0] if via else nodes[b][:2])
    end=port(b,via[-1] if via else nodes[a][:2])
    points=[start,*via,end]
    assert all(x==u or y==v for (x,y),(u,v) in zip(points,points[1:]))
    add(svg,'polyline',points=' '.join(f'{x},{y}' for x,y in points),fill='none',stroke=ink,
        **{'stroke-width':'2','marker-end':'url(#arrow)'})
    style='endArrow=block;strokeWidth=2;strokeColor='+ink+';'+anchor(a,start,'exit')+anchor(b,end,'entry')
    edge=add(root,'mxCell',id=f'e{i}',source=a,target=b,parent='1',edge='1',style=style)
    geo=add(edge,'mxGeometry',relative='1',attrib={'as':'geometry'})
    if via:
        pts=add(geo,'Array',attrib={'as':'points'})
        for x,y in via: add(pts,'mxPoint',x=str(x),y=str(y))
for i,(a,b,via,guard) in enumerate(edges):
    if outgoing[a]>1 and a!='fork': assert guard
    if incoming[b]>1: assert b=='join' or nodes[b][2]==44
    if guard:
        label,x,y=guard
        box('guard'+str(i),x,y,len(label)*7.1+18,21,'['+label+']',fill='white',color='#854409',size=14,bold=True)
assert outgoing['fork']==incoming['join']==2
assert set(outgoing)-set(incoming)=={'start'}
assert set(incoming)-set(outgoing)=={'success','rejected'}
for doc,ext in [(svg,'svg'),(file,'drawio')]:
    ElementTree(doc).write(out/('FYP.'+ext),encoding='utf-8',xml_declaration=True)
