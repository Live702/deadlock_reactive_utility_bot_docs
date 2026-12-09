"""USER's reversible container-color pass. Uses existing palette tokens only.
This pass changes surface colors and borders, never paths, wording or geometry.
31 already supplies the approved reference treatment and is intentionally untouched.
"""
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
SVG=ROOT/'diagrams'
NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)

def frame(bounds,color,alpha=.22,base='background-secondary',lane=False):
    return dict(bounds=tuple(map(float,bounds)),color=color,alpha=alpha,base=base,lane=lane)

SCHEMES={
 'alphalisk-flow-cut-12.svg':[
  frame((40,138,380,7060),'blue',.08,lane=True),
  frame((450,138,490,7060),'copper',.06,lane=True),
  frame((970,138,430,7060),'teal',.08,lane=True),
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
    rects=list(root.iter('{'+NS+'}rect'))
    selected={}
    specs=SCHEMES[name]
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
    path.write_text(ET.tostring(root,encoding='unicode')+'\n')
    return {'name':name,'containers':len(specs),'member_surfaces':members}

def shade_all():
    return [shade_one(name) for name in SCHEMES]

if __name__=='__main__':
    for result in shade_all():print(result)
