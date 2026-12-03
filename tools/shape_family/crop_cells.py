import json,os,sys,collections,numpy as np
os.environ['GUJI_WORKSPACE']='/home/user/995ejelvk0-quan-tang-wen'
from guji_manager._cv import load_book, sources as S
from guji_manager.cli_source import _src, _locate
from open_guji_cv.clustering.normalize import normalize_patch
from PIL import Image
# input: json list of cell ids; output npz per vol with bits (normalized) and png raw crops
ids=json.load(open(sys.argv[1])); outd=sys.argv[2]; os.makedirs(outd+'/png',exist_ok=True)
P='/home/user/995ejelvk0-quan-tang-wen/products'
byv=collections.defaultdict(lambda: collections.defaultdict(list))
for i in ids:
    v,pg,col,slot=i.split(':')[:4]; byv[v][int(pg)].append(i)
src=_src()
allids=[];bits=[]
for v,pages in sorted(byv.items()):
    book=load_book(v); bid,vol=_locate(src,S,v)
    table=S.read_table(src,bid,vol,book.source_rev)
    sub=dict(table); sub['pages']=[p for p in table['pages'] if int(p['page']) in pages]
    S.pull(src,sub,book.raw_path)
    for pg,cells in pages.items():
        cs=json.load(open(f'{P}/{v}/cell_shrink/p{pg:04d}.json'))['char_index']
        bb={c['id']:c for col in cs['columns'] for c in col['chars']}
        try: im=Image.open(book.raw_path(pg)).convert('L')
        except Exception as e: print('noimg',v,pg,e); continue
        a=np.array(im)
        for cid in cells:
            c=bb.get(cid)
            if not c: continue
            x0,y0,x1,y1=[int(round(t)) for t in c['bbox_page']]
            W=a.shape[1]; p=a[max(y0,0):y1,max(W-1-x1,0):W-1-x0]
            if p.size==0: continue
            Image.fromarray(p).save(f"{outd}/png/{cid.replace(':','_')}.png")
            allids.append(cid); bits.append(normalize_patch(p))
        try: book.raw_path(pg).unlink()
        except Exception: pass
    print(v,len(allids),flush=True)
    import shutil; shutil.rmtree(os.path.expanduser('~/.cache/guji-data/sha256'),ignore_errors=True)
np.savez_compressed(outd+'/cells.npz',ids=np.array(allids),bits=np.packbits(np.stack(bits).astype(bool),axis=1))
