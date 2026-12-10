"""Add floating review addresses without moving any existing SVG content.

USER requested the existing Alphalisk item-reference convention on every diagram.
Addresses are local row.column positions; enclosing frames use separate grp. labels.
Before/revised versions share addresses. Alphalisk already has its own references.
"""
from pathlib import Path
import xml.etree.ElementTree as E

ROOT=Path(__file__).resolve().parents[2]
NS='http://www.w3.org/2000/svg'
TAG='{'+NS+'}'
E.register_namespace('',NS)

# x/y are the top-left of an existing item, in its own SVG coordinate space.
ITEMS={
 'historical-workspace-team-map.svg':[
  (530,18,'1.3'),(530,130,'2.3'),
  (80,276,'3.1'),(530,276,'3.3'),(930,276,'3.5'),
  (48,486,'4.1'),(296,486,'4.2'),(544,486,'4.3'),
  (792,486,'4.4'),(1040,486,'4.5'),
  (48,700,'5.1'),(296,700,'5.2'),(544,700,'5.3'),
 ],
 'bot-behavior-refinement-flow.svg':[
  (465,165,'1.2'),(55,415,'2.1'),(395,415,'2.2'),
  (735,415,'2.3'),(1075,415,'2.4'),(380,710,'3.2'),
  (515,995,'4.2'),(90,1265,'5.1'),(815,1265,'5.3'),
  (450,1535,'6.2'),(90,1800,'7.1'),(380,2080,'8.2'),
 ],
 'historical-run183-containment-interfaces.svg':[
  (110,405,'1.1'),(1370,455,'1.2'),
  (110,830,'2.1'),(1370,855,'2.2'),
  (245,1315,'3.1.1'),(650,1315,'3.1.2'),(1370,1340,'3.2'),
  (110,1685,'4.1'),(1370,1755,'4.2'),
 ],
 'perception-inputs.svg':[
  (110,158,'1.1'),(110,330,'2.1'),(990,385,'2.2'),
  (110,585,'3.1'),(990,640,'3.2'),(110,840,'4.1'),(990,895,'4.2'),
 ],
 'reactive-utility-selection-cycle.svg':[
  (90,175,'1.1'),(790,175,'1.3'),(350,470,'2.2'),
  (220,755,'3.2'),(90,1070,'4.1'),(790,1070,'4.3'),
 ],
 'native-bridge-and-reconstruction.svg':[
  (85,250,'1.1'),(775,250,'1.2'),(85,530,'2.1'),
  (775,530,'2.2'),(85,845,'3.1'),(775,845,'3.2'),(775,1060,'4.2'),
 ],
 'historical-movement-paths.svg':[
  (85,365,'1.1'),(775,365,'1.2'),
  (85,655,'2.1'),(775,655,'2.2'),(180,1030,'3.1'),
 ],
 'intended-modular-architecture.svg':[
  (90,170,'1.2'),(90,390,'2.1'),(560,390,'2.2'),(980,390,'2.3'),
  (940,795,'3.3.1'),(1180,795,'3.3.2'),(90,1090,'4.2'),
 ],
 'reconstruction-evidence-stages.svg':[
  (90,180,'1.1'),(790,180,'1.2'),(90,425,'2.1'),(790,425,'2.2'),
  (90,670,'3.1'),(790,670,'3.2'),(90,915,'4.1'),(790,915,'4.2'),
 ],
 'valve-brain-task-cycle.svg':[
  (350,180,'1.1'),(350,490,'2.1'),(350,800,'3.1'),(350,1110,'4.1'),
 ],
}

# Frames are already drawn. References sit in their existing heading margin.
GROUPS={
 'historical-run183-containment-interfaces.svg':[
  (30,155),(60,270),(1120,270),(1145,390),
  (85,770),(85,1230),(1145,1230),
 ],
 'perception-inputs.svg':[(960,330)],
 'native-bridge-and-reconstruction.svg':[(50,170),(740,170)],
 'historical-movement-paths.svg':[(50,170),(740,170)],
 'intended-modular-architecture.svg':[(920,700)],
}

# Standalone items and non-rectangular records need addresses; group copy does not.
ANNOTATIONS={
 'historical-workspace-team-map.svg':[(814,690,'5.4')],
 'bot-behavior-refinement-flow.svg':[(750,1770,'7.3')],
}

POSITIONS={
 ('historical-run183-containment-interfaces.svg','4.1'):(170,1675),
 ('bot-behavior-refinement-flow.svg','6.2'):(560,1525),
 ('perception-inputs.svg','2.1'):(760,320),
 ('perception-inputs.svg','2.2'):(1300,375),
}

def label(parent,x,y,text,anchor='start'):
    e=E.SubElement(parent,TAG+'text',{
      'x':str(x),'y':str(y),'fill':'var(--text-secondary)',
      'font-size':'14','font-weight':'400',
      'font-family':'"IBM Plex Mono",Consolas,monospace',
      'text-anchor':anchor,'class':'item-ref'})
    e.text=text

def apply_one(path,canonical):
    root=E.parse(path).getroot()
    for parent in root.iter():
        for el in list(parent):
            if el.get('id')=='diagram-item-references':parent.remove(el)
    target=root
    if canonical=='historical-workspace-team-map.svg':
        target=root.find(TAG+'svg')
        assert target is not None
    refs=E.SubElement(root,TAG+'g',{
      'id':'diagram-item-references','pointer-events':'none',
      'aria-label':'Item and group references'})
    if target is not root:
        # Put labels in the outer canvas so the top USER reference is not clipped
        # by the map's nested SVG viewport. Preserve its exact coordinate mapping.
        vx,vy,vw,vh=map(float,target.get('viewBox').split())
        w,h=float(target.get('width')),float(target.get('height'))
        scale=min(w/vw,h/vh)
        tx=float(target.get('x','0'))+(w-vw*scale)/2-vx*scale
        ty=float(target.get('y','0'))+(h-vh*scale)/2-vy*scale
        refs.set('transform',f'translate({tx} {ty}) scale({scale})')
    if canonical=='historical-run183-containment-interfaces.svg':
        # Reserve a real reference gutter between the managed-heap description
        # and its nested group. Its first card moves with that header band.
        for rect in root.iter(TAG+'rect'):
            if (rect.get('x'),rect.get('y'),rect.get('width'),rect.get('height'))==('1145','350','910','840'):
                rect.set('y','390');rect.set('height','800')
            elif (rect.get('x'),rect.get('y'),rect.get('width'),rect.get('height'))==('1146','351','908','838'):
                rect.set('y','391');rect.set('height','798')
        for card in root.iter(TAG+'g'):
            if card.get('data-bounds')=='1370,415,670,170':
                card.set('data-bounds','1370,455,670,170')
                for el in card.iter():
                    if 'y' in el.attrib:el.set('y',str(float(el.get('y'))+40).removesuffix('.0'))
        for text in root.iter(TAG+'text'):
            if text.text=='CLOSED SOURCE':
                text.set('x','990');text.set('y','804')
            if text.text=='DEADWORKS MANAGED ASSEMBLIES' and text.get('y')=='384':
                text.set('y','424')
    rects=[el for el in target.iter(TAG+'rect')
           if el.get('data-shading-layer') is None]
    for x,y,address in ITEMS[canonical]:
        assert any(float(r.get('x','0'))==x and float(r.get('y','0'))==y
                   and float(r.get('width','0'))>100 for r in rects),(path,x,y)
        lx,ly=POSITIONS.get((canonical,address),(x,y-10))
        label(refs,lx,ly,'fig.'+address)
    for index,(gx,gy) in enumerate(GROUPS.get(canonical,[]),1):
        label(refs,gx,gy-10,'grp.'+str(index))
    for x,y,address in ANNOTATIONS.get(canonical,[]):
        label(refs,x,y,'fig.'+address)
    path.write_text(E.tostring(root,encoding='unicode')+'\n')
    return len(list(refs))

def apply_all():
    results=[]
    for canonical in ITEMS:
        paths=[ROOT/'diagrams'/canonical]
        before=ROOT/'diagrams-original'/(canonical.removesuffix('.svg')+'-before-palette-review.svg')
        if before.exists():paths.append(before)
        if canonical=='historical-workspace-team-map.svg':
            option=ROOT/'diagrams/historical-workspace-team-map-label-fit-review.svg'
            if option.exists():paths.append(option)
        for path in paths:
            results.append({'asset':str(path.relative_to(ROOT)),
                            'references':apply_one(path,canonical)})
    return results

if __name__=='__main__':
    for result in apply_all():print(result)
