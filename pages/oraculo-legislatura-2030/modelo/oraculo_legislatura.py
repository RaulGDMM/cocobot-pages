#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EL ORÁCULO DE LA LEGISLATURA 2026-2030 — motor de simulación reproducible (v1.1)

Página pública:  https://raulgdmm.github.io/cocobot-pages/pages/oraculo-legislatura-2030/
Sello:           2026-11-30T00:00+01:00 (ningún dato posterior al 29-11-2026 entra en el modelo)

MÉTODO
  Monte Carlo mensual (dic-2026 → dic-2030, 49 pasos), 10.000 trayectorias.
  • PIB: trayectoria central anclada en las previsiones institucionales (BdE/Funcas)
    con un componente cíclico persistente AR(1) y escenarios de recesión sorteados.
  • Inflación: energía (shock Oriente Próximo, AR con picos) + subyacente (ciclo).
  • BCE: regla simple sobre la inflación; Euríbor 12m = depósito + spread inercial.
  • Paro: ley de Okun sobre el PIB. Deuda: dinámica ρ−g con desviación de la senda
    (sesgo AIReF) e impulso fiscal (deflactación IRPF + IVA alimentos).
  • Vivienda/alquiler: escasez de oferta que se relaja con los visados, tipos y ciclo.
  • Política: investidura, coalición PP-Vox y riesgos mensuales (ruptura de coalición,
    disolución —más probable si la economía falla—, moción de censura) acoplados a la
    economía. Legislatura completa = ninguna convocatoria antes de dic-2030.
  • Leyes: sorteos bernoullianos con capacidad legislativa (1.0 coalición / 0.8 minoría
    / ×0.7 post-ruptura / ×0.15 tras convocatoria electoral).

ANCLAJES (fuentes publicadas ANTES del 29-11-2026; citadas en la web, sección Fuentes)
  PIB: +2,6% 2026 y +2,2% 2027 (Banco de España, proyecciones oct-2026); consenso largo
       ~1,4-1,5% (potencial). IPC: ~3,4% 2026, ~2,5% 2027 (BdE sep / Panel Funcas sep).
  Paro: 10,18% en el 3T2026 (INE, EPA). Facilidad de depósito BCE 2,50% tras la subida
       del 10-sep-2026; Euríbor dic-2026 ~2,9-3,3% y dic-2027 ~2,7-3,1 (CaixaBank
       Research oct-26: 2,65; Bankinter 4T26: 3,00-3,10; Funcas sep-26: 2,70).
  Deuda: senda oficial 100,9% PIB en 2026 (Hacienda, 18-nov-2025); AIReF (2026): sin
       medidas adicionales el déficit vuelve a ~2,9% en 2029.
  Vivienda: +12,2% a/a en 2T2026 (INE IPV); alquiler +5,6% a/a en octubre (Idealista).
  Inmigración irregular: 44.238 llegadas entre el 1-ene y el 15-nov-2026, +39,4%
       interanual (Interior). Pacto UE Migración y Asilo operativo desde junio-2026.
  Resultado 29-N: PP 133 · PSOE 115 · Vox 52 (+UPN/SALF: bloque investidura 187).

REPRODUCIR
  python3 oraculo_legislatura.py     (Python 3.8+, solo stdlib, determinista)
  → escribe sim_legislatura.json e imprime su SHA-256. Ese hash ES el sello público.
"""
import json, math, random, hashlib, statistics as st

SEED = 20261130
NRUN = 10000
NM = 49                                   # 0 = dic-2026 … 48 = dic-2030
YEAR = [2026 if m == 0 else 2027 + (m - 1) // 12 for m in range(NM)]

# Trayectorias centrales del PIB por año (instituciones + deriva al potencial)
G_ANCHOR = {2026: 2.6, 2027: 2.10, 2028: 1.65, 2029: 1.45, 2030: 1.40}
H_ROTO = {2027: 0.09, 2028: 0.14, 2029: 0.18, 2030: 0.05}     # ruptura Vox, hazard anual
H_DISOL = {2027: 0.03, 2028: 0.065, 2029: 0.10, 2030: 0.00}   # adelanto electoral

A = dict(gpot=1.50, u0=10.15, debt0=100.7, def0=2.20, dep0=2.50, app0=56.0)

def simulate(rng):
    r = rng
    g = G_ANCHOR[2026] + r.gauss(0, 0.15)          # ritmo de salida (dic-2026)
    z = 0.0                                        # ciclo persistente (AR1)
    pcore, pe = 2.30, 5.2
    dep = A['dep0']; eu12 = dep + 0.42
    u, debt = A['u0'], A['debt0']
    hp, rent, app = 11.0, 5.6, A['app0']

    rec27 = r.random() < 0.16          # recesión energética/global 2027 (shock MO)
    rec29 = r.random() < 0.14          # aterrizaje brusco 2029 (tipos altos)
    crisis_mig = r.random() < 0.18     # crisis migratoria aguda 2027

    invest = r.random() < 0.96
    coal = invest and r.random() < 0.55
    cens = r.random() < 0.012
    snap = 0 if invest else 5
    if cens: snap = 18
    roto = False
    pc = 1.0 if coal else (0.80 if invest else 0.0)

    M = {}
    def law(name, p):
        p_eff = p * pc if (snap == 0 or snap > 14) else p * 0.15
        M[name] = 1 if r.random() < p_eff else 0
    law('fiscal27', 0.86)         # deflactación IRPF + IVA alimentos 0% (1er sem. 2027)
    law('derog_vivienda', 0.72)   # derogación Ley de Vivienda + nueva ley del suelo (2027)
    law('extranjeria', 0.68)      # reforma Ley de Extranjería (2027)
    law('amnistia', 0.62)         # derogación ley de amnistía (2027-28)
    law('memoria', 0.66)          # ley de concordia sustitutoria (2028-29)
    law('educacion', 0.55)        # 9ª ley educativa (2028-29)
    law('cgpj', 0.42)             # vocales electos por jueces (2027-28)
    law('jornada', 0.48)          # derogar/modificar las 37,5 h (2027-28)
    law('pacto_sanidad', 0.52)    # plan de Atención Primaria (2027-28)
    law('centros_retorno', 0.25)  # centros de retorno extraterritoriales (antes de 2030)

    out = {k: [] for k in ('g','pi','u','dep','eu12','hp','rent','app','debt','defc','arr')}

    for m in range(NM):
        y = YEAR[m]
        # ── riesgos políticos ──
        if snap == 0 and m >= 1:
            if coal and not roto and r.random() < H_ROTO[y] / 12:
                roto = True
                if r.random() > 0.72: snap = min(m + 3, 60)
                else: pc = max(0.55, pc * 0.70)
            hd = H_DISOL[y] / 12 * (2.2 if z < -1.0 else 1.0)
            if r.random() < hd: snap = min(m + 3, 60)
            if r.random() < 0.010 / 12: snap = min(m + 3, 60)

        # ── PIB: ancla institucional + ciclo persistente + shock de recesión ──
        z += (-0.30 * z) / 12 + 0.21 * r.gauss(0, 1)
        rec = 0.0
        if rec27 and 6 <= m <= 17: rec = -2.6 * math.exp(-((m - 11) ** 2) / 24)
        if rec29 and 28 <= m <= 41: rec = -2.2 * math.exp(-((m - 35) ** 2) / 24)
        impulse = 1.1 if (m >= 7 and M['fiscal27']) else 0.0   # rebajas fiscales 2027
        g_target = G_ANCHOR[y] + (0.35 if y == 2027 and M['fiscal27'] else 0.0)
        g += (g_target - g) * 1.6 / 12 + 0.10 * r.gauss(0, 1)
        g_annual = g + 1.15 * z + rec + impulse * 0.15 * math.exp(-((m - 12) ** 2) / 60)

        # ── inflación ──
        spike = 12.0 if (rec27 and m == 6) else 0.0
        pe += (1.5 - pe) * 0.55 / 12 + spike + 0.90 * r.gauss(0, 1)
        pi = 0.78 * pcore + 0.22 * pe
        pcore += (1.95 - pcore) * 0.40 / 12 - 0.05 * (g_annual - A['gpot']) / 12 + 0.055 * r.gauss(0, 1)
        pcore = max(0.6, pcore)

        # ── BCE y Euríbor ──
        dep += max(-0.55, min(0.55, 0.85 * (pi - 2.35))) / 12 + 0.008 * r.gauss(0, 1)
        dep = max(1.6, min(3.25, dep))
        eu12 += ((dep + 0.38 + 0.08 * (pi - 2.3)) - eu12) * 2.2 / 12 + 0.024 * r.gauss(0, 1)

        # ── paro (Okun) ──
        u += (-0.40 * (g_annual - A['gpot'])) / 12 + 0.028 * r.gauss(0, 1)

        # ── fiscal y deuda ──
        defc = A['def0'] + 0.22 + 0.28 * M['fiscal27'] + 0.55 * max(0.0, -z) \
               + (0.15 if m > 30 else 0.0) + 0.045 * r.gauss(0, 1)
        gnom = (g_annual + pi) / 100.0
        rho = (eu12 - 0.15) / 100.0
        debt += (defc + debt * (rho - gnom) / (1 + gnom)) / 12

        # ── vivienda y alquiler ──
        supply = 8.2 - 1.25 * ((m + 1) / 12.0)
        boost = 0.5 if (M['derog_vivienda'] and m > 12) else 0.0
        hp += (supply - 0.9 * (eu12 - 2.85) - 2.2 * max(0.0, -z) + boost
               + 0.55 * r.gauss(0, 1) - hp) * 0.25
        rent += (6.0 - 0.80 * ((m + 1) / 12.0) - 1.2 * max(0.0, -z)
                 + 0.40 * r.gauss(0, 1) - rent) * 0.25

        # ── llegadas irregulares (media mensual; tendencia a la baja por externalización) ──
        k_pol = 0.90 if M['extranjeria'] else 1.0
        arr = (47500 / 12) * math.exp(-0.011 * (m + 1)) * k_pol * math.exp(0.16 * r.gauss(0, 1))
        if crisis_mig and 6 <= m <= 14: arr *= 2.0
        out['arr'].append(arr)

        # ── aprobación ──
        scandal = -1.1 if r.random() < 0.015 else 0.0
        app += 0.06 * (g_annual - 1.7) - 0.05 * (pi - 2.5) - (0.020 if m < 12 else 0.013) \
               - 0.005 + 0.42 * r.gauss(0, 1) + scandal
        app = max(24.0, min(64.0, app))

        for k, v in (('g', g_annual), ('pi', pi), ('u', u), ('dep', dep), ('eu12', eu12),
                     ('hp', hp), ('rent', rent), ('app', app), ('debt', debt), ('defc', defc)):
            out[k].append(v)

    snap_eff = 0 if snap > 46 else snap
    return out, M, dict(invest=invest, coal=coal, roto=roto, cens=cens, snap=snap_eff)

def pct(v, p):
    v = sorted(v); return v[min(len(v) - 1, int(len(v) * p))]

def main():
    master = random.Random(SEED)
    runs = [simulate(random.Random(master.getrandbits(63))) for _ in range(NRUN)]
    years = lambda key, r, y: [v for m, v in enumerate(r[0][key]) if YEAR[m] == y]

    RES = {'semilla': SEED, 'n': NRUN, 'sello': '2026-11-30T00:00+01:00',
           'macro': {'arr': {}}, 'politica': {}, 'leyes': {}, 'series': {}}

    for key in ('g', 'pi', 'u', 'eu12', 'hp', 'rent', 'app', 'debt', 'defc'):
        RES['macro'][key] = {}
        for y in (2027, 2028, 2029, 2030):
            vals = [st.mean(years(key, r, y)) for r in runs]
            RES['macro'][key][y] = [round(pct(vals, .5), 2), round(pct(vals, .1), 2), round(pct(vals, .9), 2)]

    for y in (2027, 2028, 2029, 2030):
        tot = [sum(years('arr', r, y)) for r in runs]
        RES['macro']['arr'][y] = [round(pct(tot, .5)), round(pct(tot, .1)), round(pct(tot, .9))]

    P = RES['politica']
    P['investidura_ene2027'] = round(sum(r[2]['invest'] for r in runs) / NRUN, 4)
    P['coalicion_Vox_2027'] = round(sum(r[2]['coal'] for r in runs) / NRUN, 4)
    P['Feijoo_gobierna_dic2027'] = round(sum(r[2]['snap'] == 0 or r[2]['snap'] > 12 for r in runs) / NRUN, 4)
    P['Feijoo_gobierna_dic2028'] = round(sum(r[2]['snap'] == 0 or r[2]['snap'] > 24 for r in runs) / NRUN, 4)
    P['Feijoo_gobierna_dic2029'] = round(sum(r[2]['snap'] == 0 or r[2]['snap'] > 36 for r in runs) / NRUN, 4)
    P['legislatura_completa'] = round(sum(r[2]['snap'] == 0 for r in runs) / NRUN, 4)
    P['elecciones_2027'] = round(sum(1 <= r[2]['snap'] <= 12 for r in runs) / NRUN, 4)
    P['elecciones_2028_2029'] = round(sum(13 <= r[2]['snap'] <= 36 for r in runs) / NRUN, 4)
    coals = [r for r in runs if r[2]['coal']]
    P['ruptura_coalicion_si_hay'] = round(sum(r[2]['roto'] for r in coals) / max(1, len(coals)), 4)
    P['mocion_censura'] = round(sum(r[2]['cens'] for r in runs) / NRUN, 4)
    P['recesion_2027'] = 0.16

    for k in ('fiscal27', 'derog_vivienda', 'extranjeria', 'amnistia', 'memoria', 'educacion',
              'cgpj', 'jornada', 'pacto_sanidad', 'centros_retorno'):
        RES['leyes'][k] = round(sum(r[1][k] for r in runs) / NRUN, 4)

    for key in ('g', 'pi', 'u', 'eu12', 'hp', 'rent', 'app', 'debt', 'defc', 'arr'):
        med, lo, hi = [], [], []
        for m in range(NM):
            col = [r[0][key][m] for r in runs]
            med.append(round(pct(col, .5), 2)); lo.append(round(pct(col, .1), 2)); hi.append(round(pct(col, .9), 2))
        RES['series'][key] = med; RES['series'][key + '_p10'] = lo; RES['series'][key + '_p90'] = hi

    # próximas generales (se celebren en 2030 o antes): voto del bloque derecha
    rr = random.Random(SEED ^ 0xBEEF)
    ok = 0
    for r in runs:
        u_end = st.mean(r[0]['u'][-8:]); a_end = st.mean(r[0]['app'][-8:])
        mu = 45.8 + 0.22 * (a_end - 45) - 0.7 * max(0.0, u_end - 9.5)
        ok += rr.gauss(mu, 2.5) >= 46.5          # ~46,5% del voto válido ≈ 176 escaños
    P['mayoria_bloque_derecha_proximas'] = round(ok / NRUN, 4)

    js = json.dumps(RES, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    open('sim_legislatura.json', 'w', encoding='utf-8').write(js)
    print(json.dumps(RES['macro'], indent=1, ensure_ascii=False))
    print(json.dumps(RES['politica'], indent=1, ensure_ascii=False))
    print(json.dumps(RES['leyes'], indent=1, ensure_ascii=False))
    print('SHA256:', hashlib.sha256(js.encode()).hexdigest())

if __name__ == '__main__':
    main()
