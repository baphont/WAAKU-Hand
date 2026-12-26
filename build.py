"""WAAKU Hand editable source and TTF builder. Copyright 2026 JC.WAAKU. OFL-1.1."""
import argparse, gzip, io, json, sys, lzma
from pathlib import Path
from array import array
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphComponent,GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'sources'

def export(p):
    f=TTFont(p,recalcTimestamp=False)
    SOURCE.mkdir(exist_ok=True)
    xml=io.BytesIO()
    f.saveXML(xml,skipTables=['glyf','loca'])
    (SOURCE/(p.stem+'.ttx.gz')).write_bytes(gzip.compress(xml.getvalue(),compresslevel=4,mtime=0))
    tab=f['glyf']
    with gzip.open(SOURCE/(p.stem+'.jsonl.gz'),'wt',encoding='utf8',compresslevel=4) as stream:
        for n in f.getGlyphOrder():
            gl=tab[n]
            row={'name':n}
            if gl.isComposite():
                assert all(not hasattr(c,'transform') for c in gl.components)
                row['parts']=[[c.glyphName,c.x,c.y,c.flags] for c in gl.components]
            elif gl.numberOfContours:
                row.update(ends=gl.endPtsOfContours,xy=list(gl.coordinates),flags=list(gl.flags))
            assert not getattr(gl,'program',None) or not gl.program.getBytecode()
            stream.write(json.dumps(row,separators=(',',':'))+'\n')
    print('export',p.name,flush=True)

def glyph(row):
    g=Glyph()
    if 'parts' in row:
        g.numberOfContours=-1
        g.components=[]
        for name,x,y,flags in row['parts']:
            c=GlyphComponent()
            c.glyphName,c.x,c.y,c.flags=name,x,y,flags
            g.components.append(c)
    elif 'xy' in row:
        g.coordinates=GlyphCoordinates(row['xy'])
        g.flags=array('B',row['flags'])
        g.endPtsOfContours=row['ends']
        g.numberOfContours=len(g.endPtsOfContours)
        g.program=Program()
        g.program.fromBytecode(b'')
        if len(g.coordinates)!=len(g.flags) or len(g.flags)!=g.endPtsOfContours[-1]+1:
            raise ValueError(row['name'])
    return g

def source(stem,kind):
    path=SOURCE/(stem+'.'+kind)
    if path.is_file():return path.open('rb')
    packed=Path(str(path)+'.gz')
    if packed.is_file():return gzip.open(packed,'rb')
    parts=[Path(str(path)+f'.{n}.xz') for n in (1,2)]
    # LZMAFile reads concatenated XZ streams as one JSON Lines document.
    return lzma.LZMAFile(io.BytesIO(b''.join(p.read_bytes() for p in parts)),'rb')

def build(stem,folder):
    with source(stem,'ttx') as stream:
        f=TTFont(recalcTimestamp=False)
        f.importXML(io.BytesIO(stream.read()))
    f['loca']=newTable('loca')
    tab=f['glyf']=newTable('glyf')
    tab.glyphOrder=f.getGlyphOrder()
    tab.glyphs={}
    with source(stem,'jsonl') as stream:
        for row in map(json.loads,stream):
            name=row['name']
            if name in tab.glyphs:raise ValueError(name)
            tab.glyphs[name]=glyph(row)
    if set(tab.glyphs)!=set(tab.glyphOrder):raise ValueError('Glyph names differ from layout')
    folder.mkdir(parents=True,exist_ok=True)
    dest=folder/(stem+'.ttf')
    f.save(dest)
    print('build',dest.name,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['build','export'])
    parser.add_argument('stem',nargs='*',help='Font file stems, or all six by default')
    parser.add_argument('--out',type=Path,default=ROOT/'build')
    args=parser.parse_args()
    for stem in args.stem or sorted(p.name[:-7] for p in SOURCE.glob('*.ttx.gz')) or sorted(p.stem for p in ROOT.glob('*.ttf')):
        if args.action=='build':build(stem,args.out)
        else:export(ROOT/(stem+'.ttf'))
