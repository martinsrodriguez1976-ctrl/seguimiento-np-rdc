# Une la plantilla con np_historico.json y genera index.html autocontenido
import json, sys, os
d = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(d, '..', 'np_historico.json')
data = json.load(open(src, encoding='utf-8'))
assert data.get('rows') and data.get('cli'), 'json sin filas'
t = open(os.path.join(d, 'plantilla.html'), encoding='utf-8').read()
js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(t.replace('__NP_DATA__', js))
print('ok', len(data['rows']), 'filas', data['ext'])
