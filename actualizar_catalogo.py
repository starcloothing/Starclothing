"""Actualiza el catálogo conservando las imágenes como archivos locales."""
from pathlib import Path
import json
R=Path(__file__).resolve().parent
D=json.loads((R/'productos.json').read_text(encoding='utf-8'))
assert isinstance(D['products'],list) and D['store']['whatsapp'].isdigit()
assert len({p['id'] for p in D['products']})==len(D['products']), 'IDs duplicados'
D['product_count']=len(D['products']);D['categories']=sorted({p['category'] for p in D['products']})
images=[D['store']['logo']]+[im['local'] for p in D['products'] for im in p['images']]+[p['image'] for p in D.get('wholesale_packs',[])]
for image in images:
 path=(R/image).resolve()
 assert image.startswith('assets/') and path.is_relative_to(R.resolve()) and path.is_file(), 'Falta imagen local: '+image
safe=json.dumps(D,ensure_ascii=False).replace('</','<'+chr(92)+'/')
(R/'productos.js').write_text('window.STAR_CATALOG = '+safe+';',encoding='utf-8')
s=(R/'index.html').read_text(encoding='utf-8')
s=s.replace('<link rel="stylesheet" href="styles.css">','<style>'+(R/'styles.css').read_text(encoding='utf-8')+'</style>')
s=s.replace('<script src="productos.js"></script>','<script>window.STAR_CATALOG = '+safe+';</script>')
s=s.replace('<script src="app.js"></script>','<script>'+(R/'app.js').read_text(encoding='utf-8')+'</script>')
(R/'catalogo.html').write_text(s,encoding='utf-8')
print('Catálogo actualizado: '+str(D['product_count'])+' productos con imágenes en assets/.')
