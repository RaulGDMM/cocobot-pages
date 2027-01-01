#!/usr/bin/env python3
"""Valida un dossier: estructura + que cada cita_literal exista en el fichero de corpus indicado.
Uso: python3 check_dossier.py 04-ram"""
import json,sys,re,os,unicodedata
B='./'
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    s=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',s)
    s=re.sub(r'[*_`#|>\\]','',s)
    s=s.translate(str.maketrans({'“':'"','”':'"','«':'"','»':'"','’':"'",'‘':"'",'–':'-','—':'-','−':'-','\u00a0':' '}))
    return re.sub(r'\s+',' ',s).strip().lower()
t=sys.argv[1]; err=[]; warn=[]
try: d=json.load(open(f'{B}dossiers/{t}.json',encoding='utf-8'))
except Exception as e: print('ERROR JSON:',e); sys.exit(1)
for k in ('titular','situacion_hoy','hechos','pronosticos_terceros','predicciones_candidatas','contradicciones','incertidumbre_clave','en_tu_bolsillo','fechas_2027'):
    if k not in d: err.append(f'falta la clave {k}')
if len(d.get('hechos',[]))<10: err.append('hechos: minimo 10')
if len(d.get('pronosticos_terceros',[]))<3: err.append('pronosticos_terceros: minimo 3')
if not 5<=len(d.get('predicciones_candidatas',[]))<=8: err.append('predicciones_candidatas: entre 5 y 8')
cache={}
ok=0
for grupo in ('hechos','pronosticos_terceros'):
    for i,h in enumerate(d.get(grupo,[])):
        tag=f'{grupo}[{i}]'
        for k in ('afirmacion','fecha_dato','url','fichero','cita_literal'):
            if k not in h: err.append(f'{tag}: falta {k}')
        q=h.get('cita_literal') or ''
        f=h.get('fichero')
        if not f:
            warn.append(f'{tag}: fuente extra sin fichero ({h.get("url")})'); continue
        p=os.path.join(B,'corpus',f)
        if not os.path.exists(p): err.append(f'{tag}: no existe corpus/{f}'); continue
        if p not in cache: cache[p]=norm(open(p,encoding='utf-8').read())
        u=open(p,encoding='utf-8').readline().replace('URL:','').strip()
        if u!=h.get('url') and '_resultados' not in f: err.append(f'{tag}: la url no coincide con la del fichero ({u})')
        if len(q)<25: err.append(f'{tag}: cita demasiado corta')
        elif norm(q) not in cache[p]: err.append(f'{tag}: la cita NO aparece literal en {f}: {q[:90]!r}')
        else: ok+=1
for i,p in enumerate(d.get('predicciones_candidatas',[])):
    for k in ('enunciado','criterio_verificacion','donde_se_comprueba','probabilidad','por_que','que_la_haria_fallar'):
        if k not in p: err.append(f'predicciones_candidatas[{i}]: falta {k}')
    if not isinstance(p.get('probabilidad'),(int,float)) or not 3<=p.get('probabilidad',0)<=97: err.append(f'predicciones_candidatas[{i}]: probabilidad debe ser numero 3-97')
print(f'{t}: {ok} citas comprobadas'); 
for w in warn: print('AVISO',w)
for e in err: print('ERROR',e)
print('RESULTADO:', 'OK' if not err else f'{len(err)} errores'); sys.exit(bool(err))
