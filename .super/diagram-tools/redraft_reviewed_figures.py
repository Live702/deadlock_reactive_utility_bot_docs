"""Targeted redraw from USER's N0 review. Never regenerates protected D02 assets.
Preserved predecessors: .super/pre2026.12.09-02.04-diagram-review/.
"""
from pathlib import Path
from html import escape
import json
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'diagrams'
TOKENS=json.loads((OUT/'design-tokens.json').read_text())
NS='http://www.w3.org/2000/svg'

class Drawing:
    def __init__(self,w,h,title,subtitle,fig):
        self.w,self.h=w,h
        self.bg=[];self.edges=[];self.nodes=[];self.labels=[]
        css=':root{'+''.join('--'+k+':'+v+';' for k,v in TOKENS.items())+'}'
        css+='''text{font-family:Inter,"IBM Plex Sans",Arial,sans-serif;fill:var(--text-primary)}
.title{font-size:32px;font-weight:700}.sub{font-size:20px;fill:var(--text-secondary)}
.group-title{font-size:17px;font-weight:700;letter-spacing:.7px;fill:var(--text-secondary)}
.head{font-size:25px;font-weight:650}.body{font-size:21px;fill:var(--text-secondary)}
.tech{font-family:"IBM Plex Mono",Consolas,monospace;font-size:18px;fill:var(--text-secondary)}
.caption,.edge-label{font-size:18px;fill:var(--text-secondary)}
.edge{fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.main{stroke:var(--accent-teal)}.call{stroke:var(--accent-blue)}
.read{stroke:var(--accent-orange);stroke-dasharray:7 5}
.feedback{stroke:var(--accent-violet);stroke-dasharray:6 5}
.warn{stroke:var(--accent-red)}
'''
        self.start=f'<svg xmlns="{NS}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc><style>{css}</style><defs>'
        for kind,color in [('main','teal'),('call','blue'),('read','orange'),('feedback','violet'),('warn','red')]:
            self.start+=f'<marker id="{kind}" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="var(--accent-{color})"/></marker>'
        self.start+='</defs>'
        self.bg.append(f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="var(--background-primary)" stroke="var(--border-default)"/>')
        self.text(40,35,fig+' · DEADLOCK BOT', 'group-title')
        self.text(40,78,title,'title')
        self.text(40,113,subtitle,'sub')
    def text(self,x,y,s,cls='body',target=None,extra=''):
        (self.labels if target is None else target).append(f'<text x="{x}" y="{y}" class="{cls}" {extra}>{escape(s)}</text>')
    def group(self,x,y,w,h,title,lines=(),surface='background-secondary',border='border-default',tint=None):
        self.bg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="var(--{surface})" stroke="var(--{border})"/>')
        if tint:
            color,opacity=tint
            self.bg.append(f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="13" fill="var(--{color})" opacity="{opacity}"/>')
        self.text(x+24,y+34,title,'group-title',target=self.nodes)
        for i,line in enumerate(lines): self.text(x+24,y+70+29*i,line,'body',target=self.nodes)
    def card(self,x,y,w,h,title,lines=(),tech=None,accent='blue',small=False,surface='background-panel',border='border-default',tint=None):
        self.nodes.append(f'<g class="card" data-bounds="{x},{y},{w},{h}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="var(--{surface})" stroke="var(--{border})"/>')
        if tint:
            color,opacity=tint
            self.nodes.append(f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="10" fill="var(--{color})" opacity="{opacity}"/>')
        self.nodes.append(f'<rect x="{x}" y="{y+18}" width="3" height="{h-36}" rx="1.5" fill="var(--accent-{accent})"/>')
        self.text(x+22,y+40,title,'head',self.nodes,extra='style="font-size:21px"' if small else '')
        for i,line in enumerate(lines): self.text(x+22,y+77+i*29,line,'body',self.nodes,extra='style="font-size:18px"' if small else '')
        if tech:self.text(x+22,y+h-22,tech,'tech',self.nodes)
        self.nodes.append('</g>')
    def edge(self,d,kind='main',arrow=True,id=None):
        # The dark halo distinguishes crossings from true joins.
        attrs=f' data-link="{escape(id)}"' if id else ''
        self.edges.append(f'<g{attrs}><path d="{d}" fill="none" stroke="var(--background-secondary)" stroke-width="7"/><path d="{d}" class="edge {kind}"'+(f' marker-end="url(#{kind})"' if arrow else '')+'/></g>')
    def dot(self,x,y,kind='main'):
        color={'main':'teal','call':'blue','read':'orange','feedback':'violet','warn':'red'}[kind]
        self.edges.append(f'<circle cx="{x}" cy="{y}" r="4" fill="var(--accent-{color})"/>')
    def label(self,x,y,s,anchor='middle'):
        self.text(x,y,s,'edge-label',extra=f'text-anchor="{anchor}"')
    def note(self,s):
        self.text(40,self.h-30,s,'caption')
    def save(self,name):
        (OUT/name).write_text(self.start+''.join(self.bg)+''.join(self.edges)+''.join(self.nodes)+''.join(self.labels)+'</svg>\n')

# N0:55. Preserve the model and simplify the three avoidable staircase paths.
p=OUT/'reactive-utility-selection-cycle.svg'
s=p.read_text()
s=s.replace('M370 350V415H540V464','M540 350V470')
s=s.replace('M1070 350V415H900V464','M900 350V470')
s=s.replace('M350 840H285V1015H370V1064','M370 920V1070')
s=s.replace('x="237.25" y="970"','x="417.25" y="970"').replace('x="310" y="989"','x="490" y="989"')
s=s.replace('x="720" y="693" class="edge-label" text-anchor="middle"','x="750" y="693" class="edge-label" text-anchor="start"')
# Keep edge labels beside the paths; oversized backplates had covered card borders.
root=ET.fromstring(s)
ET.register_namespace('',NS)
for child in list(root):
    if child.tag.endswith('rect') and child.get('height')=='25' and child.get('rx')=='5':root.remove(child)
# USER's half-step stagger: left edges Execution 90, scoring 220, candidates 350.
for card in root.findall('{'+NS+'}g'):
    if card.get('data-bounds')=='350,755,740,165':
        card.set('data-bounds','220,755,740,165')
        for element in card.iter():
            if 'x' in element.attrib:
                element.set('x',str(float(element.get('x'))-130).removesuffix('.0'))
p.write_text(ET.tostring(root,encoding='unicode')+'\n')

# N0:79. Alternative configurations, their explanatory text and one shared interface.
f=Drawing(1440,1220,'Two controllers, one player-movement interface',
          'HMC and NVMC are alternative historical configurations; the selected path supplies the input command.','fig.9')
f.group(50,170,650,700,'HMC / HOMEBREW MOVEMENT CONTROLLER',[
    'Our code also scales axes near the goal.',
    'The input helper’s internal implementation',
    'was not established by our source reading.'])
f.group(740,170,650,700,'NVMC / NATIVE VALVE MOVEMENT CONTROLLER',[
    'Schedule state remains in this path.',
    'An AI setting alone does not establish',
    'that the brain’s think loop has stopped.'])
f.card(85,365,580,165,'Our route follower',[
    'Engine path query → waypoints.',
    'Our code picks and advances the next waypoint.'],accent='blue')
f.card(775,365,580,165,'Move order to Valve’s bot',[
    'Installs a forced movement schedule.'],tech='CAI_BaseNPC.MoveTo(...)',accent='copper')
f.card(85,655,580,165,'Deadworks input helper',[
    'The helper fills movement input.'],tech='Bots.SetMoveInput(...)',accent='teal')
f.card(775,655,580,165,'Valve scheduler & navigator',[
    'Task execution advances the path.',
    'ApplyMovement fills movement input.'],accent='copper')
f.edge('M375 530V655'); f.label(395,595,'target point · look direction · jump','start')
f.edge('M1065 530V655'); f.label(1045,595,'forced-go task → navigation','end')
f.edge('M375 820V950H720',arrow=False)
f.edge('M1065 820V950H720',arrow=False)
f.dot(720,950)
f.label(720,916,'Either configuration supplies the command')
f.edge('M720 950V1030')
f.card(180,1030,1080,130,'Engine player movement',[
    'Forward / sideways axes & button bits → ordinary pawn movement.'],accent='teal')
f.note('The junction denotes alternative configurations sharing an interface; it does not combine two active controllers.')
f.save('historical-movement-paths.svg')

# N0:91. Separate adapters; direct, centered feedback completes the cycle.
f=Drawing(1440,1310,'Separate deciding from carrying out the decision',
          'Intended module responsibilities; conceptual boundaries rather than process or memory boundaries.','fig.10')
f.card(90,170,1260,125,'Game facts available to the bot',[
    'Team sight, public state & feedback from actions already being executed.'],accent='teal')
f.card(90,390,370,180,'Perception',[
    'Collect & organize facts','into a decision snapshot.'],accent='moss')
f.card(560,390,345,180,'Reactive utility',[
    'Build & score actions.','Choose a goal & target.'],accent='blue')
f.card(980,390,370,180,'Chosen intent',[
    'Where to go.','What to engage.'],accent='gold')
f.edge('M275 295V390'); f.label(440,345,'queries & observations')
f.edge('M460 480H560'); f.label(510,450,'snapshot')
f.edge('M905 480H980'); f.label(942,450,'intent')
f.group(920,700,490,285,'Execution adapters')
f.edge('M1165 570V700');f.label(1135,640,'typed goal / target','end')
f.edge('M1165 700V765',arrow=False)
f.edge('M1165 765H1045V795');f.edge('M1165 765H1285V795');f.dot(1165,765)
f.card(940,795,210,155,'Movement',['Travel axes','& buttons.'],accent='copper',small=True)
f.card(1180,795,210,155,'Aim',['View angles','& fire.'],accent='copper',small=True)
f.edge('M1045 950V1010H1165',arrow=False);f.edge('M1285 950V1010H1165',arrow=False);f.dot(1165,1010)
f.edge('M1165 1010V1090');f.label(1285,1060,'input command')
f.card(90,1090,1260,140,'Engine player-input path',[
    'Movement axes, view angles & button bits drive the pawn through normal game code.'],accent='teal')
f.edge('M275 1090V570',kind='feedback');f.label(405,805,'resulting game state')
f.note('Movement and aim can change independently while the utility model continues to select the goal and target.')
f.save('intended-modular-architecture.svg')

# N0:31. Retain all nine nodes, ownership scopes and 13 original relationships.
# Exact methods stay with their participating boxes and edges, not in a lookup table.
f=Drawing(2160,2080,'One process: containment & game interfaces',
          'Historical run 183 · build 6883 · original ownership scopes and call relationships retained.','fig.4')
f.start=f.start.replace('.title{font-size:32px','.title{font-size:38px').replace('.group-title{font-size:17px','.group-title{font-size:24px').replace('.head{font-size:25px','.head{font-size:30px').replace('.body{font-size:21px','.body{font-size:24px')
f.group(30,155,2100,1850,'DEADWORKS.EXE / ONE VIRTUAL ADDRESS SPACE',[
    'CPU and OS memory protection do not isolate these components; the groups show ownership and allocation.'])
f.group(60,270,980,1665,'NATIVE CODE & NATIVE HEAPS',[
    'C/C++ allocation; Valve owns and frees its native objects.'],surface='background-inset',border='accent-deep-teal')
f.group(1120,270,960,1665,'.NET 10 / CORECLR / MANAGED HEAP',[
    'Deadworks starts CoreCLR (native); CoreCLR owns the GC heap.'],surface='background-tertiary',border='accent-muted-violet',tint=('accent-violet',.14))
f.group(85,770,930,340,'DEADWORKS NATIVE HOST',surface='background-tertiary',border='border-emphasis',tint=('accent-copper',.10))
f.text(990,804,'CLOSED SOURCE','group-title',extra='text-anchor="end"')
f.group(85,1230,930,670,'',surface='background-secondary',border='border-blue',tint=('accent-blue',.12))
f.text(600,1264,'SERVER.DLL / VALVE','group-title')
f.group(1145,350,910,840,'DEADWORKS MANAGED ASSEMBLIES',surface='background-secondary',border='border-emphasis',tint=('accent-copper',.16))
f.group(1145,1230,910,670,'OUR ASSEMBLIES / SAME MANAGED HEAP',[
    'One additional thread: our evidence writer.'],surface='background-secondary',border='accent-gold',tint=('accent-gold',.14))
f.card(110,405,880,145,'Source 2 engine DLLs',[
    'engine2 · schemasystem · navsystem · vphysics2'],accent='teal')
f.card(110,830,880,245,'Signature resolution, detours & native callbacks',[
    'NativeCallbacks table: 181 function pointers.',
    'NpcMoveTo · NpcStopMoving · NpcSetEnemy · NpcSetSchedule',
    'BotGetMoveInput · BotGetMatchFlagOffset · SetConVar*',
    'ExecuteServerCommand · NavFindPath · TraceShapeFn'],accent='copper',surface='background-hover',border='border-emphasis')
f.card(650,1315,340,185,'Game objects',[
    'Entities · pawns',
    'CCitadelGameRules',
    'CCitadelPlayerBot (C)'],accent='moss')
f.card(245,1315,365,165,'Valve brain',[
    'npc_player_bot_brain',
    'Conditions · SelectSchedule',
    'Tasks & enemy choice'],accent='blue')
f.card(110,1685,880,165,'Valve execution code',[
    'Navigator: path follow & steer',
    'Locomotion input · aim/fire',
    'Ability & shop routines'],accent='copper')
f.text(110,1880,'Valve allocates and frees its objects; their native layouts are private.','body')
f.card(1370,415,670,170,'DeadworksManaged.dll / EntryPoint',[
    '33 static entry methods & the plugin loader.',
    'EntryPoint.Initialize(nint callbacksPtr)',
    'receives the NativeCallbacks table.'],accent='teal',surface='background-hover',border='border-emphasis')
f.card(1370,855,670,275,'DeadworksManaged.Api.dll',[
    'CAI_BaseNPC · Bots · Nav · Trace · ConVar · Server',
    'CAI_BaseNPC.MoveTo / Stop / SetEnemy / SetSchedule',
    'CCitadelPlayerBotNPCBrain.ApplyMovement',
    'Bots.SetAiEnabled · ConVar.Set*',
    'Server.ExecuteCommand',
    'Nav.FindPath · Trace.TraceShape',
    'SchemaAccessor<T>: field offsets via GetSchemaField'],accent='blue',surface='background-hover',border='border-emphasis')
f.card(1370,1340,670,265,'FirstBot.dll / our plugin',[
    '19 plugin classes : DeadworksPluginBase',
    'OnGameFrame(bool,bool,bool)',
    'OnProcessUsercmds(evt)',
    'OnAbilityAttempt(evt) · OnTakeDamage(evt) …',
    'Read-only Marshal.Read*(base + offset), without an API:',
    'B brain · C bot · E enemy services · S senses · G rules',
    'Raw fields decoded on build 6882.'],accent='gold',surface='background-hover',border='accent-gold',tint=('accent-gold',.10))
f.card(1370,1755,670,125,'Our supporting assemblies',[
    'Bot.Perception · Bot.Utility (ValveReplica)',
    'Bot.Contracts · Bot.Host'],accent='violet',surface='background-hover',border='accent-gold',tint=('accent-gold',.10))
# Each link ID maps directly to an original edge, including separate initialize/event paths.
f.edge('M550 550V830','call',id='engine->dwn')
f.label(570,655,'Engine frame / usercmd / damage hooks','start')
f.label(570,686,'Detours in the closed host','start')
f.edge('M990 875H1060V470H1370','call',id='dwn->entry:initialize')
f.label(1170,450,'CLR hosting','start')
f.edge('M990 935H1100V530H1370','call',id='dwn->entry:events')
f.label(1170,510,'33 entry methods','start')
f.edge('M2040 490H2120V1425H2040','call',id='entry->plug')
f.text(2095,1000,'Virtual calls on IDeadworksPlugin','edge-label',extra='text-anchor="middle" transform="rotate(90 2095 1000)"')
f.edge('M1610 1605V1755','call',id='plug->libs'); f.label(1640,1690,'Ordinary .NET project-reference calls','start')
f.edge('M1900 1340V1130','call',id='plug->api');f.label(1875,1210,'Managed wrapper calls','end')
f.edge('M1370 1040H990','call',id='api->dwn');f.label(1170,1015,'Function pointers','start')
f.edge('M1370 1100H1080V1370H990','call',id='api->game');f.label(1170,1080,'Schema read/write','start')
f.edge('M1370 1420H990','read',id='plug->game');f.label(1170,1395,'Raw read','start')
f.edge('M1370 1550H520V1480','read',id='plug->brain')
f.label(550,1585,'Read brain fields: +0x1564 re-pick deadline;','start')
f.label(550,1615,'+0x1890 pending ability …','start')
f.edge('M430 1075V1315','warn',id='dwn->brain')
f.label(455,1155,'NpcMoveTo → ForceNpcGo 0x1805f3c10','start')
f.label(455,1186,'→ SCHED_FORCED_GO (enters the brain’s schedule system)','start')
f.edge('M150 1075V1685','call',id='dwn->exec')
f.label(175,1580,'Resolved-address calls:','start')
f.label(175,1610,'BotGetMoveInput, nav, trace','start')
f.edge('M430 1480V1685','call',id='brain->exec');f.label(450,1650,'tasks invoke','start')
f.note('Managed wrappers hold nint Handle pointers into Valve memory. Historical configuration; later standalone native integration is a separate path.')
# Top key: compact samples, centered group; meanings differ by style as well as labels.
for x,kind,label in [(487,'call','Calls / control'),(887,'read','Read-only observation'),(1397,'warn','Move order enters brain')]:
    f.edge(f'M{x} 135H{x+70}',kind)
    f.label(x+85,141,label,'start')
f.save('historical-run183-containment-interfaces.svg')

for name in ['historical-run183-containment-interfaces.svg','reactive-utility-selection-cycle.svg','historical-movement-paths.svg','intended-modular-architecture.svg']:
    ET.parse(OUT/name)
    print(name)

# Preserve USER's subsequent container-shading treatment after targeted regeneration.
from shade_containment_groups import shade_all
shade_all()
