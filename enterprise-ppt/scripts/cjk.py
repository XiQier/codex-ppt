"""Resolve aliases in newly generated single-family CJK slides; never edit in-place."""
import argparse,subprocess,re
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as ET

def repair(deck,dest,family):
    if deck.suffix.lower()!='.pptx' or dest.suffix.lower()!='.pptx':
        raise ValueError('请指定两个 .pptx 文件')
    if dest.exists():raise ValueError('目标文件已存在，改用新的输出名')
    result=subprocess.run(['fc-match','-f','%{family}',family],capture_output=True,text=True,check=True)
    if family.casefold() not in [f.strip().casefold() for f in result.stdout.split(',')]:
        raise ValueError('找不到指定的字体 '+family)
    count=0
    with ZipFile(deck,'r') as src,ZipFile(dest,'x') as out:
        for info in src.infolist():
            data=src.read(info)
            if re.fullmatch(r'ppt/(?:slides/slide|notesSlides/notesSlide)\d+\.xml',info.filename):
                xml=ET.fromstring(data,parser=ET.XMLParser(resolve_entities=False,no_network=True))
                for run in xml.xpath('//*[local-name()="rPr" or local-name()="defRPr" or local-name()="endParaRPr"]'):
                    for child in run:
                        name=child.get('typeface','')
                        if name.startswith(('+mj-','+mn-')) or name=='Microsoft YaHei':
                            child.set('typeface',family)
                            count+=1
                data=ET.tostring(xml,xml_declaration=True,encoding='UTF-8',standalone=True)
            out.writestr(info,data)
    print('已为新副本明确指定字体',family,'共',count,'处。请用 proof 复核。')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path)
    ap.add_argument('output',type=Path)
    ap.add_argument('--family',default='Noto Sans CJK SC')
    args=ap.parse_args()
    repair(args.source,args.output,args.family)
