#!/usr/bin/env python3
"""Lee en Alternate.es el precio más bajo EN STOCK de las cuatro piezas que se siguen en la página.
Uso: python3 precios.py   (imprime JSON; no escribe nada)"""
import html, json, re, sys, urllib.request
PIEZAS = {
 'ram32': ('ddr5+32gb+2x16+6000', lambda n, c: 'Capacidad: 32 GB (2x 16 GB)' in c and 'DDR5-6000' in c and 'SO-DIMM' not in n),
 'ssd1tb': ('ssd+nvme+1tb+m.2', lambda n, c: re.search(r'Capacidad: (1 TB|1000 GB)', c) and 'externo' not in n.lower()),
 'grafica16': ('rtx+5060+ti+16gb', lambda n, c: 'RTX 5060 Ti' in n and re.search(r'Memoria: 16 GB', c)),
 'rtx5090': ('geforce+rtx+5090+32gb', lambda n, c: 'Chip gráfico: NVIDIA GeForce RTX 5090' in c),
}
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36', 'Accept-Language': 'es-ES,es'}
def lee(q, vale):
    u = f'https://www.alternate.es/listing.xhtml?q={q}&s=price_asc'
    t = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read().decode('utf-8', 'replace')
    out = []
    for b in re.findall(r'<a href="([^"]+)" class="card[^"]*productBox(.*?)</a>', t, re.S):
        x = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b[1])))
        n = re.search(r'product-name font-weight-bold">(.*?)</div>', b[1], re.S); n = html.unescape(re.sub(r'<[^>]+>', '', n[1])).strip() if n else ''
        ps = [float(p.replace('.', '').replace(',', '.')) for p in re.findall(r'€ ?([\d.]+,\d\d)', x)]
        if ps and re.search(r'\bEn stock\b', x) and vale(n, x): out.append((min(ps), n, 'https://www.alternate.es' + html.unescape(b[0])))
    return u, sorted(out)
r = {}
for k, (q, f) in PIEZAS.items():
    try:
        u, l = lee(q, f); r[k] = {'precio': l[0][0], 'producto': l[0][1], 'enlace': l[0][2], 'busqueda': u, 'en_stock_en_la_pagina': len(l)} if l else {'error': 'sin resultados en stock', 'busqueda': u}
    except Exception as e: r[k] = {'error': str(e)}
json.dump(r, sys.stdout, ensure_ascii=False, indent=1); print()
