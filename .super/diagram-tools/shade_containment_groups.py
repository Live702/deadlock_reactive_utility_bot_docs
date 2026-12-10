"""USER's reversible container-color pass. Uses existing palette tokens only.
This pass changes surfaces and borders, never paths or local card placement.
The Alphalisk heading band also reserves space for centered titles and subtitles.
Alphalisk uses role-colored cards and headings instead of full-height column panels.
31 already supplies the approved reference treatment and is intentionally untouched.
"""
from pathlib import Path
from copy import deepcopy
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
SVG=ROOT/'diagrams'
NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)

def frame(bounds,color,alpha=.22,base='background-secondary',lane=False):
    return dict(bounds=tuple(map(float,bounds)),color=color,alpha=alpha,base=base,lane=lane)

SCHEMES={
 'alphalisk-flow-cut-12.svg':[
  frame((452,700,484,1340),'gold',.22),
  frame((982,500,406,2240),'teal',.24),
  frame((44,2070,892,670),'copper',.22),
  frame((28,3000,1376,4100),'blue',.10),
  frame((982,3200,406,480),'violet',.24),
  frame((452,3740,936,1760),'copper',.24),
  frame((44,5900,1344,1140),'blue',.24),
 ],
 'perception-inputs.svg':[
  frame((960,330,440,705),'violet',.26,base='background-inset'),
 ],
 'native-bridge-and-reconstruction.svg':[
  frame((50,170,650,1100),'copper',.24),
  frame((740,170,650,1100),'blue',.24),
 ],
 'historical-movement-paths.svg':[
  frame((50,170,650,700),'blue',.24),
  frame((740,170,650,700),'copper',.24),
 ],
 'intended-modular-architecture.svg':[
  frame((920,700,490,285),'copper',.24),
 ],
}

# USER's second, minimal palette pass. Positions identify existing surfaces only;
# they never create process nodes, change labels or reroute connections.
CARD_PALETTES={
 'historical-workspace-team-map.svg':{
  (530,18):'gold', (530,130):'teal', (530,276):'blue',
  (80,276):'violet', (930,276):'violet',
  (48,486):'blue', (296,486):'copper', (544,486):'copper',
  (792,486):'blue', (1040,486):'blue',
  (48,700):'ash', (296,700):'ash', (544,700):'ash',
 },
 'bot-behavior-refinement-flow.svg':{
  (465,165):'gold', (55,415):'gold', (395,415):'blue',
  (735,415):'copper', (1075,415):'violet', (380,710):'copper',
  (515,995):'teal', (90,1265):'gold', (815,1265):'violet',
  (450,1535):'blue', (90,1800):'gold', (380,2080):'violet',
 },
 'perception-inputs.svg':{
  (110,158):'teal', (110,330):'moss', (110,585):'blue',
  (110,840):'copper', (990,385):'violet',
  (990,640):'violet', (990,895):'violet',
 },
 'reactive-utility-selection-cycle.svg':{
  (90,175):'gold', (790,175):'moss', (350,470):'teal',
  (220,755):'gold', (90,1070):'copper', (790,1070):'blue',
 },
 'reconstruction-evidence-stages.svg':{
  (90,180):'blue', (790,180):'blue',
  (90,425):'gold', (790,425):'gold',
  (90,670):'teal', (790,670):'teal',
  (90,915):'copper', (790,915):'copper',
 },
 'valve-brain-task-cycle.svg':{
  (350,180):'moss', (350,490):'blue',
  (350,800):'copper', (350,1110):'teal',
 },
}

def color_cards(root,name):
    palette=CARD_PALETTES.get(name,{})
    if not palette:return 0
    parents={el:parent for parent in root.iter() for el in parent}
    matched=set()
    for r in list(root.iter('{'+NS+'}rect')):
        x,y,w,h=bounds(r)
        if (x,y) not in palette or w<100 or h<60:continue
        color=palette[(x,y)];matched.add((x,y));parent=parents[r]
        # Replace any weaker earlier overlay on this exact surface.
        children=list(parent);index=children.index(r)
        if index+1<len(children) and children[index+1].get('data-shading-layer')=='containment-color-pass':
            parent.remove(children[index+1])
        keep_original(r)
        r.set('fill','var(--background-secondary)')
        r.set('stroke','var(--accent-'+color+')')
        alpha=.16 if color=='ash' else .34
        if name=='reconstruction-evidence-stages.svg' and x==790:alpha=.24
        if name=='perception-inputs.svg' and x==990:alpha=.24
        wash(parent,r,color,alpha)
        # Match existing badges and stripes to their surface's semantic family.
        for sibling in list(parent):
            if sibling.tag!='{'+NS+'}rect' or sibling is r:continue
            sx,sy,sw,sh=bounds(sibling)
            if sx==x and sw==3 and y<sy<y+h:
                keep_original(sibling);sibling.set('fill','var(--accent-'+color+')')
            if parent.get('class') in ('card','map-node') and 30<=sw<=45 and sh<=31:
                keep_original(sibling);sibling.set('stroke','var(--accent-'+color+')')
    assert matched==set(palette),(name,set(palette)-matched)
    # The existing evidence cylinder is a record surface, never a new box.
    if name=='bot-behavior-refinement-flow.svg':
        store=root.find(".//{"+NS+"}g[@class='evidence-store']")
        assert store is not None
        for shape in list(store):
            if shape.tag not in ('{'+NS+'}path','{'+NS+'}ellipse'):continue
            keep_original(shape)
            shape.set('fill','var(--background-secondary)')
            shape.set('stroke','var(--accent-violet)')
            tint=deepcopy(shape)
            tint.set('fill','var(--accent-violet)');tint.set('stroke','none')
            tint.set('opacity','.34');tint.set('pointer-events','none')
            tint.set('data-shading-layer','containment-color-pass')
            store.insert(list(store).index(shape)+1,tint)
    return len(matched)

def bounds(el):
    return tuple(float(el.get(k,'0')) for k in ('x','y','width','height'))

def contains(a,b):
    x,y,w,h=a;xx,yy,ww,hh=b
    return xx>=x and yy>=y and xx+ww<=x+w and yy+hh<=y+h

def keep_original(rect):
    if 'data-shading-original-fill' not in rect.attrib:
        rect.set('data-shading-original-fill',rect.get('fill','none'))
        rect.set('data-shading-original-stroke',rect.get('stroke','none'))

def wash(parent,rect,color,alpha):
    x,y,w,h=bounds(rect)
    inset=1
    rx=max(0,float(rect.get('rx','0'))-inset)
    overlay=ET.Element('{'+NS+'}rect',{
      'x':str(x+inset),'y':str(y+inset),'width':str(w-2*inset),'height':str(h-2*inset),
      'rx':str(rx),'fill':'var(--accent-'+color+')','opacity':str(alpha),
      'data-shading-layer':'containment-color-pass','pointer-events':'none'})
    parent.insert(list(parent).index(rect)+1,overlay)

def shade_one(name):
    path=SVG/name
    root=ET.parse(path).getroot()
    # Regeneration and repeated passes use one overlay per selected surface.
    for parent in root.iter():
        for el in list(parent):
            if el.get('data-shading-layer')=='containment-color-pass':parent.remove(el)
    parents={el:parent for parent in root.iter() for el in parent}
    if name=='alphalisk-flow-cut-12.svg':
        # Columns are an actor/record axis, not parents of the process groups.
        # Their panels disappear behind the groups and formerly left misleading feet.
        lane_bounds={(40.,138.,380.,7060.),(450.,138.,490.,7060.),(970.,138.,430.,7060.)}
        for r in list(root.iter('{'+NS+'}rect')):
            if bounds(r) in lane_bounds:parents[r].remove(r)
        flow=root.find(".//{"+NS+"}g[@id='development-flow']")
        assert flow is not None
        # Reserve the extra band once; all existing flow geometry moves together.
        if flow.get('transform')=='translate(0 96)':
            flow.set('transform','translate(0 144)')
            root.set('height','7364')
            root.set('viewBox','0 0 1440 7364')
            canvas=[r for r in root.findall('{'+NS+'}rect')
                    if bounds(r)==(1.,1.,1438.,7314.)]
            assert len(canvas)==1
            canvas[0].set('height','7362')
        assert flow.get('transform')=='translate(0 144)'
        for text in list(flow.findall('{'+NS+'}text')):
            if (text.get('y')=='162' and text.get('class')=='lane') or text.get('id','').startswith('column-'):
                flow.remove(text)
        for key,x,title,subtitle,family in [
          ('user',230,'USER','Actions from phone or computer','gold'),
          ('instances',695,'INSTANCES','LLM reasoning & workflows','teal'),
          ('records',1185,'RECORDS','MD & other files','violet')]:
            for suffix,y,label,size,color in [
              ('title',140,title,30,'--accent-'+family),
              ('subtitle',167,subtitle,15,'--text-secondary')]:
                heading=ET.SubElement(flow,'{'+NS+'}text',{
                  'id':'column-'+key+'-'+suffix,'x':str(x),'y':str(y),
                  'text-anchor':'middle','class':'lane',
                  'style':f'font-size:{size}px;font-weight:{700 if suffix=="title" else 400};fill:var({color})'})
                heading.text=label
    if name=='native-bridge-and-reconstruction.svg':
        # This describes the whole Run 184 experiment, not a fourth process node.
        for group in root.findall('{'+NS+'}g'):
            if group.get('data-bounds')=='85,1060,580,165':
                for rect in list(group.findall('{'+NS+'}rect')):group.remove(rect)
                group.set('class','annotation')
                group.set('data-owner','run-184')
                group.attrib.pop('data-bounds')
    rects=list(root.iter('{'+NS+'}rect'))
    selected={}
    specs=SCHEMES.get(name,[])
    for spec in specs:
        matches=[r for r in rects if bounds(r)==spec['bounds']]
        assert len(matches)==1,(name,spec['bounds'],len(matches))
        r=matches[0];selected[r]=spec;keep_original(r)
        r.set('fill','var(--'+spec['base']+')')
        # Lane strips remain quiet. Phase/subsystem frames get their family border.
        if not spec['lane']:r.set('stroke','var(--accent-'+spec['color']+')')
        wash(parents[r],r,spec['color'],spec['alpha'])
    members=0
    for r in rects:
        if r in selected:continue
        b=bounds(r)
        parent=parents[r]
        if name=='alphalisk-flow-cut-12.svg' and parent.get('class')=='card' and b[2]>=100 and b[3]>=60:
            # Stable column identity is independent of the containing phase's shading.
            color='gold' if b[0]<450 else 'teal' if b[0]<970 else 'violet'
            keep_original(r)
            r.set('fill','var(--background-secondary)')
            r.set('stroke','var(--accent-'+color+')')
            wash(parent,r,color,.40)
            for strip in parent.findall('{'+NS+'}rect'):
                if strip.get('width')=='3':
                    keep_original(strip)
                    strip.set('fill','var(--accent-'+color+')')
            members+=1
            continue
        label_plate=b[3]==25 and r.get('rx')=='5'
        if not label_plate and (b[2]<100 or b[3]<60):continue
        owners=[s for s in specs if contains(s['bounds'],b)]
        if not owners:continue
        owner=min(owners,key=lambda s:s['bounds'][2]*s['bounds'][3])
        keep_original(r)
        original=r.get('data-shading-original-fill')
        if label_plate:
            r.set('fill','var(--'+owner['base']+')')
            wash(parents[r],r,owner['color'],owner['alpha'])
            continue
        # Keep existing annotation surfaces distinct from process cards.
        surface='background-panel' if owner['lane'] else ('background-elevated' if original=='var(--background-elevated)' else 'background-hover')
        r.set('fill','var(--'+surface+')')
        color=owner['color']
        # A1 exposes Movement and Aim as distinct members of the adapter group.
        if name=='intended-modular-architecture.svg' and b[0]==1180:color='blue'
        wash(parents[r],r,color,.04 if owner['lane'] else .09)
        members+=1
    if name=='alphalisk-flow-cut-12.svg':
        # Small row/column addresses need sufficient contrast on stronger fills.
        ident='containment-shading-contrast'
        for old in list(root):
            if old.tag=='{'+NS+'}style' and old.get('id')==ident:root.remove(old)
        style=ET.SubElement(root,'{'+NS+'}style',{'id':ident})
        style.text='.ref,.type,.lane{fill:var(--text-secondary)}'
    cards=color_cards(root,name)
    path.write_text(ET.tostring(root,encoding='unicode')+'\n')
    return {'name':name,'containers':len(specs),'member_surfaces':members,'semantic_cards':cards}

def shade_all():
    results=[shade_one(name) for name in dict.fromkeys([*SCHEMES,*CARD_PALETTES])]
    # Separate review candidate; never changes the chapter's approved typography.
    workspace=ET.parse(SVG/'historical-workspace-team-map.svg').getroot()
    fitted=0
    for group in workspace.iter('{'+NS+'}g'):
        if group.get('class')!='map-node':continue
        for text in group.findall('{'+NS+'}text'):
            if text.get('y')=='558' and text.get('font-size')=='16':
                text.set('font-size','14');fitted+=1
    assert fitted==5
    (SVG/'historical-workspace-team-map-label-fit-review.svg').write_text(
        ET.tostring(workspace,encoding='unicode')+'\n')
    from add_diagram_item_references import apply_all
    apply_all()
    return results

if __name__=='__main__':
    for result in shade_all():print(result)
