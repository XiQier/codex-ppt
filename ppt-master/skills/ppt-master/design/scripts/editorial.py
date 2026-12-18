"""Enterprise PPT checks. Optical judgment remains with the designer."""
import argparse
import art_review
from collections import Counter
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
from style_resources import installed_style

def tidy(s):
    return re.sub(r'\s+', '', str(s)).casefold()

def meaningful(s):
    return isinstance(s,str) and tidy(s) not in {'','actual','tbd','todo','-','待定','待补','…','...','ok','pass','同上','通过','n/a'}

def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))

def save(p, data):
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')

def tag(obj):
    return obj.tag.rsplit('}',1)[-1]

def num(v):
    return float(str(v).removesuffix('%'))/(100 if str(v).endswith('%') else 1)

def box(el):
    return [float(el.get(k,'0').removesuffix('px')) for k in ('x','y','width','height')]

def imgfile(e):
    return Path(e.get('href',e.get('{http://www.w3.org/1999/xlink}href',''))).name

def project_focus(el, wh, focus):
    x,y,w,h=box(el)
    iw,ih=wh
    fit=el.get('preserveAspectRatio','xMidYMid meet')
    scale=(max if 'slice' in fit else min)(w/iw,h/ih)
    a,b=(w,h) if 'none' in fit else (iw*scale,ih*scale)
    def shift(delta,axis):
        return delta*(0 if axis+'Min' in fit else 1 if axis+'Max' in fit else .5)
    l,t,r,d=focus
    left=x+shift(w-a,'x')
    top=y+shift(h-b,'Y')
    return left+l*a,top+t*b,left+r*a,top+d*b

def opacity(rect,grads,px,py):
    x,y,w,h=box(rect)
    fill=rect.get('fill','')
    if not(x<=px<x+w and y<=py<y+h) or fill in ('','none','transparent'):
        return 0
    level=num(rect.get('fill-opacity',1))*num(rect.get('opacity',1))
    if not fill.startswith('url('):
        return level
    g=grads.get(fill[5:-1])
    if g is None or g.get('gradientTransform') or g.get('gradientUnits')=='userSpaceOnUse':
        return 0
    u,v=num(g.get('x1',0)),num(g.get('y1',0))
    dx,dy=num(g.get('x2',1))-u,num(g.get('y2',0))-v
    f=(((px-x)/w-u)*dx+((py-y)/h-v)*dy)/max(dx*dx+dy*dy,1e-12)
    stops=sorted((num(e.get('offset',0)),num(e.get('stop-opacity',1))) for e in g if tag(e)=='stop')
    if not stops: return 0
    if f<stops[0][0]: return level*stops[0][1]
    for (i,a),(j,b) in zip(stops,stops[1:]):
        if i<=f<j: return level*(a+(b-a)*(f-i)/(j-i))
    return level*stops[-1][1]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def tokens(p):
    return [b[0] for b in p['blocks']]

class Check:
    def __init__(self,project,plan,legacy=False,width=1920):
        self.root=project
        self.skill_root=Path(__file__).resolve().parents[1]
        self.plan=plan or project/'analysis/editorial.json'
        self.out=project/'validation/editorial'
        self.svgs=sorted((project/'svg_output').glob('*.svg'))
        self.errors=[]
        self.warnings=[]
        data=read(self.plan)
        self.legacy=legacy
        self.width=width
        self.direction=data.get('direction')
        self.pages=data.get('pages',[])
        self.snapshots=[]
        self.files={self.plan}
    def error(self,kind,msg):
        self.errors.append(f'{kind} {msg}')
    def warn(self,kind,msg):
        self.warnings.append(f'{kind} {msg}')
    def planning(self):
        if not self.pages: self.error('PLAN','缺少逐页构思')
        style_id=self.direction.get('style_id') if isinstance(self.direction,dict) else None
        try:
            selected = installed_style(self.root, style_id)
            if selected['spec']:
                self.files.update(Path(p) for p in [selected['spec'], *selected['references'], *selected['examples'], *selected['assets']])
        except (ValueError, TypeError, OSError) as exc:
            self.error('STYLE', str(exc))
        prev=None
        for n,p in enumerate(self.pages,1):
            if not isinstance(p,dict): raise ValueError(f'PLAN P{n}')
            for k in ('question','claim','layout','composition','visual_center','path','basis','alternative'):
                if not meaningful(p.get(k)): self.error('PLAN',f'P{n} 缺 {k}')
            if not isinstance(p.get('blocks'),list) or not p['blocks'] or not all(
                isinstance(b,list) and len(b)==3 and all(meaningful(x) for x in b) for b in p['blocks']):
                self.error('PLAN',f'P{n} 缺画面锚词、作用、出处')
            if not isinstance(p.get('visuals'),dict):
                self.error('PLAN',f'P{n} visuals 应为字典，无图用空字典')
                continue
            for k,v in p['visuals'].items():
                if not isinstance(v,list) or len(v)!=2 or not meaningful(v[0]) or not isinstance(v[1],list) or len(v[1])!=4:
                    self.error('PLAN',f'P{n} {k} 缺图像任务或焦点框')
                    continue
                a,b,c,d=v[1]
                if not(0<=a<c<=1 and 0<=b<d<=1): self.error('PLAN',f'P{n} {k} 焦点框无效')
                file=self.root/'images'/k
                if not file.is_file(): self.error('PLAN',f'P{n} 未找到 {k}')
                self.files.add(file)
            if prev and tidy(prev.get('layout'))==tidy(p.get('layout')) and not meaningful(p.get('repeat_reason')):
                self.error('REPEAT',f'P{n-1}、P{n} 构图相同，请调整或写明对照理由')
            if prev and tidy(prev.get('claim'))==tidy(p.get('claim')):
                self.warn('REDUNDANT',f'P{n} 结论与上一页相同')
            prev=p
        if not self.errors:art_review.intent(self)
    def geometry(self,n,p,svg):
        root=ET.parse(svg).getroot()
        allnodes=list(root.iter())
        parents={el:par for par in allnodes for el in par}
        grads={el.get('id'):el for el in allnodes if tag(el)=='linearGradient'}
        images=[e for e in allnodes if tag(e)=='image' and not e.get('href','').startswith('data:')]
        vw,vh=map(float,root.get('viewBox').replace(',',' ').split()[-2:])
        text=tidy(''.join(''.join(e.itertext()) for e in root.iter() if tag(e)=='text'))
        self.match(n,p,text,'SVG')
        used={imgfile(e) for e in images}
        if set(p['visuals'])!=used:
            self.error('ASSET',f'P{n} 计划与实图不符 {sorted(used.symmetric_difference(p["visuals"]))}')
        for el in images:
            name=imgfile(el)
            if name not in p['visuals']:continue
            par=el
            complex_frame=False
            while par is not root:
                if par.get('transform') or par.get('clip-path') or (par is not el and tag(par)=='svg'):
                    complex_frame=True
                par=parents[par]
            if complex_frame or name.lower().endswith(('.svg','.emf','.wmf')) or sum(imgfile(e)==name for e in images)>1:
                self.warn('VISUAL',f'P{n} {name} 复杂变换、矢量或多次出现，请逐处目检')
                continue
            from PIL import Image
            with Image.open(self.root/'images'/name) as im: wh=im.size
            l,t,r,b=project_focus(el,wh,p['visuals'][name][1])
            x,y,w,h=box(el)
            art_review.image_check(self,n,el,name,wh,w,h,vw)
            if l<max(0,x)-1 or t<max(0,y)-1 or r>min(vw,x+w)+1 or b>min(vh,y+h)+1:
                self.error('CROP',f'P{n} {name} 焦点框超出显示区')
            shades=[e for e in allnodes[allnodes.index(el)+1:] if tag(e)=='rect' and not e.get('transform') and tag(parents[e]) not in ('defs','clipPath','mask')]
            samples=[1-math.prod(1-opacity(e,grads,l+(r-l)*u,t+(b-t)*v) for e in shades)
                     for u in (.1,.5,.9) for v in (.1,.5,.9)]
            if max(samples)>.36:
                self.error('OCCLUDED',f'P{n} {name} 主体采样点被矩形覆盖，最高估算不透明度 {max(samples):.0%}')
        hero=max((box(e) for e in images),key=lambda a:a[2]*a[3],default=[0]*4)
        rects=[box(e) for e in root if tag(e)=='rect' and not e.get('transform')]
        # Repeated card shells and divider rules are a hard design gate. They
        # are frequent signs that content was loaded into a template instead
        # of being converted into a visual composition.
        page_area=max(vw*vh, 1)
        content_rects=[r for r in rects if r[2]*r[3] < page_area*.82]
        size_buckets=Counter((round(r[2]/vw,2),round(r[3]/vh,2)) for r in content_rects)
        repeated_shells=max(size_buckets.values(), default=0)
        line_like=sum(1 for r in content_rects if (r[2]/vw > .35 and r[3]/vh < .018) or (r[3]/vh > .35 and r[2]/vw < .018))
        if len(content_rects) >= 8 and repeated_shells >= 4:
            self.error('CARDS',f'P{n} contains too many repeated rectangle shells; rebuild the visual hierarchy')
        if line_like >= 4:
            self.error('DIVIDERS',f'P{n} contains too many divider rules; use visual relationships instead')
        self.snapshots.append(dict(page=n,svg_chars=len(text),hero=[round(t/s,2) for t,s in zip(hero,[vw,vh,vw,vh])],images=len(used),base_rects=len(rects),content_rects=len(content_rects),repeated_shells=repeated_shells,line_like=line_like))
        art_review.artwork(self,n,p,root,parents,vw,vh)
    def match(self,n,p,txt,stage):
        for a in tokens(p):
            if tidy(a) not in txt:self.error('EVIDENCE',f'P{n} {stage} 未检出关键短语 {a}')
    def audit(self):
        if len(self.pages)!=len(self.svgs):self.error('COUNT','页面数与 SVG 数量不符')
        for i,(p,f) in enumerate(zip(self.pages,self.svgs),1): self.geometry(i,p,f)
        for i,a in enumerate(self.snapshots):
            for b in self.snapshots[:i]:
                if a['hero'][2]*a['hero'][3]>.22 and max(abs(x-y) for x,y in zip(a['hero'],b['hero']))<.09:
                    if tidy(self.pages[a['page']-1].get('composition')) == tidy(self.pages[b['page']-1].get('composition')):
                        self.error('SILHOUETTE',f'P{b["page"]} / P{a["page"]} repeats the same hero silhouette and composition family')
                    else:
                        self.warn('SILHOUETTE',f'P{b["page"]} / P{a["page"]} hero placement is similar; inspect for template repetition')
        for f in [self.root/'design_spec.md',self.root/'notes/total.md',self.root/'spec_lock.md',self.root/'images/image_sources.json',*self.svgs]:
            if f.is_file():self.files.add(f)
        for d,ext in [('icons','svg'),('notes','md')]:
            self.files.update((self.root/d).rglob('*.'+ext))
        spec=self.root/'design_spec.md'
        if spec.exists():
            s=spec.read_text()
            if re.search(r'\|\s*(?:actual|TBD)\s*\|',s,re.I):self.error('METADATA','规范的尺寸或比例仍为占位值')
            actual={a for page in self.pages for a in page['visuals']}
            for a in sorted(set(re.findall(r'[\w.-]+\.(?:jpg|png|jpeg|webp)\b',s,re.I))-actual):
                self.warn('STALE',f'规范提到未用图片 {a}，核对备注、来源与修订残留')
        for p in self.pages:
            for a in p.get('retired',[]):
                for file in self.files:
                    if file.suffix=='.md' and a in file.read_text():
                        self.error('STALE',f'{file.name} 仍含旧版素材或署名 {a}')
    def fingerprint(self,deck):
        return hashlib.sha256(''.join(sha(f) for f in sorted(self.files|{deck})).encode()).hexdigest()
    def proof(self,deck):
        import fitz
        if deck is None or not deck.is_file():raise ValueError('PROOF 指定本轮导出的 PPTX 文件')
        if max(f.stat().st_mtime for f in self.files if f!=self.plan)>deck.stat().st_mtime+1:
            self.error('STALE','PPTX 早于源文件，请重新导出')
            return
        self.out.mkdir(exist_ok=True,parents=True)
        with tempfile.TemporaryDirectory(prefix='office-render-') as d:
            temp=Path(d)
            subprocess.run(['soffice','-env:UserInstallation='+(temp/'lo').as_uri(),'--headless','--convert-to','pdf','--outdir',d,str(deck)],check=True,timeout=240)
            pdf=self.out/'render.pdf'
            shutil.copyfile(temp/(deck.stem+'.pdf'),pdf)
        rendered=[]
        with fitz.open(pdf) as doc,ZipFile(deck) as z:
            if len(doc)!=len(self.pages):self.error('COUNT','PDF 页数与计划不一致')
            for i,(page,p) in enumerate(zip(doc,self.pages),1):
                obj=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
                txt=tidy(''.join(e.text or '' for e in obj.iter() if tag(e)=='t'))
                rendered_txt=tidy(page.get_text())
                self.match(i,p,txt,'PPTX')
                self.match(i,p,rendered_txt,'PDF')
                # Count CJK glyphs independently of the order of PDF text boxes.
                unseen=Counter(re.findall(r'[一-鿿]',txt))-Counter(re.findall(r'[一-鿿]',rendered_txt))
                if unseen:
                    self.error('CJK',f'P{i} PDF 较原生文字少 {sum(unseen.values())} 个汉字，排查裁切、字体、隐藏文字等。样例 {"".join(unseen)[:16]}')
                if '\ufffd' in rendered_txt or '\u25a1' in rendered_txt:self.warn('GLYPH',f'P{i} 核对缺字或方框')
                shapes=[e for e in obj.iter() if tag(e)=='sp']
                editable=sum(any(tag(e)=='t' for e in s.iter()) for s in shapes)
                lines=sum(tag(e)=='cxnSp' or (tag(e)=='prstGeom' and e.get('prst')=='line') for e in obj.iter())
                if p.get('diagram') and (editable<2 or not lines):
                    self.warn('NATIVE',f'P{i} 请核对可编辑节点与连线')
                art_review.render_check(self,i,page)
                f=self.out/f'p{i:02}.png'
                page.get_pixmap(matrix=fitz.Matrix(self.width/page.rect.width,self.width/page.rect.width),alpha=False).save(f)
                rendered.append(f)
                self.snapshots[i-1].update(native_text=editable,line_marks=lines,shapes=len(shapes))
        if shutil.which('montage') and rendered:
            for j in range(0,len(rendered),2):
                subprocess.run(['montage',*map(str,rendered[j:j+2]),'-tile','1x','-geometry','1000x+0+8','-background','#d6dee6',str(self.out/f'pair{j//2+1:02}.png')],check=True)
            subprocess.run(['montage',*map(str,rendered),'-tile','2x','-geometry','320x+5+5','-background','#d6dee6',str(self.out/'overview.jpg')],check=True)
        if not self.errors:
            save(self.out/'proof.json',dict(version=3,legacy=self.legacy,width=self.width,pdf=sha(pdf),deck=str(deck.resolve()),deck_sha256=sha(deck),digest=self.digest(deck,rendered),png={p.name:sha(p) for p in rendered},pages=self.snapshots,warnings=self.warnings))
            print('PROOF',self.out,self.digest(deck,rendered)[:12],self.width,'px')
    def digest(self,deck,rendered):
        parts=[self.fingerprint(deck),sha(self.out/'render.pdf'),sha(Path(__file__)),sha(Path(art_review.__file__)),*(sha(f) for f in rendered)]
        return hashlib.sha256(''.join(parts).encode()).hexdigest()
    def finish(self):
        file=self.out/'proof.json'
        if not file.is_file():
            self.error('PROOF','尚无渲染证据')
            return
        proof=read(file)
        if proof.get('version')!=3 or proof.get('legacy') or len(proof.get('png',{}))!=len(self.pages):
            self.error('PROOF','需用新版完整计划重新出图')
            return
        if proof['digest']!=self.digest(Path(proof['deck']),[self.out/f for f in proof['png']]) or sha(self.out/'render.pdf')!=proof['pdf'] or any(sha(self.out/f)!=digest for f,digest in proof['png'].items()):
            self.error('PROOF','版本变化，重新渲染并看图')
        review=self.out/'review.json'
        if not review.exists():
            self.error('VISUAL','请实际查看缩略图与每页 PNG 后记录观察')
            return
        d=read(review)
        if d.get('digest')!=proof['digest'][:12] or not meaningful(d.get('sequence')):
            self.error('VISUAL','缺本轮全稿审视')
        art_review.review(self,d,proof)
        if d.get('open_issues')!=[]:self.error('VISUAL','有待解决问题')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('stage',choices=['brief','plan','audit','proof','finish'])
    ap.add_argument('project',type=Path)
    ap.add_argument('deck',nargs='?',type=Path)
    ap.add_argument('--plan',type=Path)
    ap.add_argument('--legacy',action='store_true',help='旧版项目诊断，不能用作新版验收')
    ap.add_argument('--detail',action='store_true',help='按宽度 3840 渲染')
    a=ap.parse_args()
    c=Check(a.project.resolve(),a.plan,a.legacy,3840 if a.detail else 1920)
    if a.stage=='proof':(c.out/'proof.json').unlink(missing_ok=True)
    if a.legacy and a.stage in ('finish','brief'):c.error('LEGACY','旧版仅支持 plan / audit / proof 诊断')
    art_review.brief(c)
    if a.stage!='brief':c.planning()
    if a.stage in ('audit','proof','finish') and not c.errors:c.audit()
    if a.stage=='proof' and not c.errors:c.proof(a.deck.resolve() if a.deck else None)
    if a.stage=='finish' and not c.errors:c.finish()
    for i,w in enumerate(c.warnings,1):print('REVIEW',i,w)
    for e in c.errors: print('FIX',e)
    print(a.stage,len(c.pages),'pages',len(c.errors),'errors',len(c.warnings),'review signals')
    return int(bool(c.errors))

if __name__=='__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    try: sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError,OSError,ImportError,ET.ParseError,subprocess.SubprocessError) as e:
        print('FIX',e)
        sys.exit(1)
