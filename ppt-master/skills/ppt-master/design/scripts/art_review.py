"""Evidence and render checks. Design judgments stay with the reviewer."""
import math
import re
from collections import Counter

RUBRIC = "art photo message space type brand data sequence render".split()
BRIEF = "audience decision setting boundary reference concept alternative system style_id".split()
ART = "new focus hierarchy connection".split()

def good(v):
    return isinstance(v,str) and v.strip().lower() not in (
        '', 'tbd','todo','actual','待定','待补','通过','没问题','同上','ok','pass','n/a','-','...','…','无')

def required(check, data, names, label):
    if not isinstance(data,dict):
        check.error('DIRECTION',label+' 缺少分项说明')
        return False
    missing=[k for k in names if not good(data.get(k))]
    if missing: check.error('DIRECTION',label+' 请补充 '+', '.join(missing))
    return not missing

def brief(c):
    if c.legacy:return
    if required(c,c.direction,BRIEF,'全稿'):
        if c.direction['concept'].strip()==c.direction['alternative'].strip():
            c.error('DIRECTION','方向与备选案重合')

def intent(c):
    if c.legacy:return
    for n,p in enumerate(c.pages,1):
        label=f'P{n}'
        art=p.get('art')
        if not required(c,art,ART,label):continue
        if p.get('visuals'):required(c,art,['photo'],label+' 图像取舍')
        if p.get('diagram'):required(c,art,['relation'],label+' 图示语义')
        if art.get('pilot'):required(c,art,['comparison'],label+' 两案试排')
        if art.get('metric') is not None:
            m=art['metric']
            if required(c,m,['value','object','scope'],label+' 主指标'):
                if not re.search(r'\d',m['value']):c.error('METRIC',label+' 缺数值')
                if not any(m['value'].replace(' ','') in b[0].replace(' ','') for b in p['blocks']):
                    c.error('METRIC',label+' 主指标需进入 blocks，保留限定和单位')
        if any(art['new'].strip()==prior.get('art',{}).get('new','').strip() for prior in c.pages[:n-1] if isinstance(prior.get('art'),dict)):
            c.warn('REPEATED_POINT',label+' 新信息与前页相同，核对递进关系')

def compact(s):
    return re.sub(r'\s+', '', s).casefold()

def local(el):
    return el.tag.rsplit('}',1)[-1]

def artwork(c,n,p,root,parents,vw,vh):
    def inherited(e,k,default):
        while e is not None:
            if k in e.attrib:return e.get(k)
            e=parents.get(e)
        return default
    label=f'P{n}'
    icon_weights=set()
    body=[]
    sizes=[]
    records=[]
    for el in root.iter():
        if el.get('data-icon'):
            icon_weights.add(inherited(el,'stroke-width','2'))
        if local(el)!='text' or inherited(el,'data-pptx-role','')=='footer':continue
        text=compact(''.join(el.itertext()))
        if re.search(r'待填写|此处输入|点击添加|loremipsum|占位符|^t[bo]d[o]?$|^x{3,}$',text):
            c.warn('PLACEHOLDER',label+' 核对疑似占位文字 '+text[:20])
        try:size=float(inherited(el,'font-size','0').removesuffix('px'))
        except ValueError:size=0
        number_sizes=[float(span.get("font-size").removesuffix("px")) for span in el.iter() if span is not el and re.search(r"\d",span.text or "") and re.fullmatch(r"[0-9.]+(?:px)?",span.get("font-size",""))]
        records.append((text,max([size]+number_sizes)))
        if len(text)>7:body.append((size,len(text)))
        sizes.append(size)
    if len(icon_weights)>1:c.warn('ICONS',label+' 多种图标线宽，复核同组视觉重量')
    if not any(sizes):c.warn('TYPE',label+' 未获取显式字号，请检查真实字级')
    base=Counter()
    for size,count in body:base[size]+=count
    typical=base.most_common(1)[0][0] if base else min(sizes,default=0)
    if len(records)>=5 and typical and max(sizes)<typical*1.3:
        c.warn('TYPE',label+' 最大字号与主要文字接近，核对第一落点')
    art=p.get('art',{})
    m=art.get('metric') if isinstance(art,dict) else None
    if isinstance(m,dict):
        alltext=''.join(t for t,s in records)
        for k in ('object','scope','value'):
            if compact(m[k]) not in alltext:
                c.error('METRIC',label+' 正文未检出 '+m[k])
        value=compact(m['value'])
        numeric=re.search(r'\d+(?:[.,]\d+)?',value)
        matches=[(t,s) for t,s in records if value in t]
        if not matches and numeric:
            matches=[(t,s) for t,s in records if t==numeric.group()]
        if not matches or max(s for t,s in matches)<1.35*typical or all(len(t)>len(value)+6 for t,s in matches):
            c.warn('BURIED',label+' 主指标可能埋在正文或字级偏弱，检查 '+m['value'])
    c.snapshots[-1].update(typical_px=typical,max_px=max(sizes,default=0),icon_strokes=sorted(icon_weights))

def image_check(c,n,el,name,wh,w,h,vw):
    if w<=0 or h<=0:
        c.error('FRAME',f'P{n} {name} 图框没有有效宽高')
        return
    fit=el.get('preserveAspectRatio','xMidYMid meet')
    iw,ih=wh
    if 'none' in fit and abs(math.log((iw/ih)/(w/h)))>.035:
        c.warn('STRETCH',f'P{n} {name} 按非等比图框拉伸，检查实物比例')
    scale=(min if 'meet' in fit else max)(w/iw,h/ih)*c.width/vw
    if scale>1.15:c.warn('RESOLUTION',f'P{n} {name} 在 {c.width}px 单页需放大约 {scale:.2f} 倍，核对细节')

def render_check(c,n,page):
    # Use the rendered PDF, not the SVG's declared bounds.
    import fitz
    old=fitz.TOOLS.set_small_glyph_heights()
    try:
        fitz.TOOLS.set_small_glyph_heights(True)
        items=page.get_text('dict',flags=0)['blocks']
    finally:
        fitz.TOOLS.set_small_glyph_heights(old)
    boxes=[]
    for block in items:
        for ln in block.get('lines',[]):
            t=''.join(s['text'] for s in ln['spans']).strip()
            if not t:continue
            a,b,d,e=ln['bbox']
            if t in ('家','个','台','套','人','万元','万','亿','%','公里','吨','辆','°','kg','km','nm','km/h'):
                c.warn('UNIT',f'P{n} 单位 {t} 独占一行，确认和数值是否同一组')
            for (x,y,r,z,prior) in boxes:
                area=max(0,min(d,r)-max(x,a))*max(0,min(e,z)-max(y,b))
                smaller=min((r-x)*(z-y),(d-a)*(e-b))
                if smaller>0 and area>smaller*.21:
                    c.warn('OVERLAP',f'P{n} PDF 文字行框交叠 {area/smaller:.0%}，核查 {prior[:12]} / {t[:12]}')
            boxes.append((a,b,d,e,t))
            if min(a,b,page.rect.width-d,page.rect.height-e)<-1:
                c.warn('EDGE',f'P{n} PDF 文字框触及页外 {t[:20]}')
            if re.fullmatch(r'[。，、；：！？…,.!?;:·•]+',t):
                c.warn('ORPHAN',f'P{n} 单独标点 {t}，核对换行或缺字')
    for k,im in enumerate(page.get_image_info(),1):
        a,b,d,e=im['bbox']
        if (d-a)*(e-b)<page.rect.get_area()*.05:continue
        ratio=max((d-a)/im['width'],(e-b)/im['height'])*c.width/page.rect.width
        if ratio>1.2:c.warn('RASTER',f'P{n} PDF 第{k}个栅格对象放大约 {ratio:.2f} 倍，查明是照片或透明效果并查看边缘')

def review(c,d,proof):
    if c.legacy:
        c.error('LEGACY','旧稿可诊断，新版验收需补齐策划和审稿记录')
        return
    required(c,d.get('dimensions'),RUBRIC,'九维审稿')
    required(c,d,['weakest','sequence'],'全稿取舍')
    required(c,d,['reviewer','review_mode'],'视觉审稿人')
    if d.get('independent_review') is not True:
        c.error('VISUAL','需要记录独立视觉复核；制作者自填不能作为唯一交付依据')
    pages=d.get('pages')
    if not isinstance(pages,list) or len(pages)!=len(c.pages):
        c.error('VISUAL','需要逐页独立复核')
        return
    seen=set()
    for n,(row,plan) in enumerate(zip(pages,c.pages),1):
        if not required(c,row,['seen','takeaway','decision','visual_center','content_visual_connection','distinct_from_neighbors'],f'P{n}'):continue
        if compact(row['seen']) in seen:c.error('VISUAL',f'P{n} 请描述该页独有的实图观察')
        seen.add(compact(row['seen']))
        if row.get('result') not in ('keep','fixed'):
            c.error('VISUAL',f'P{n} 仍需修改或复核')
        if row.get('result')=='fixed':
            required(c,row,['before','after'],f'P{n} 修订前后变化')
    response=d.get('signals',{})
    if not isinstance(response,dict) or any(not good(response.get(str(i))) for i in range(1,len(proof['warnings'])+1)):
        c.error('SIGNALS','按 proof.json 的 warnings 顺序逐项记录复核结果，从 1 开始')

