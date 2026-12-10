"""Monta a aba DIF_CANAIS: TikTok x Shopee x ML x Site por SKU do TikTok (valores, sem fórmulas)."""
import datetime, difflib, json, re, sys, unicodedata, collections

D = sys.argv[1]
HOJE = datetime.date(2026, 12, 10)
L = lambda f: json.load(open(f'{D}/{f}.json'))['values']
g = lambda r, i: r[i] if len(r) > i else ''


def num(s):
    s = str(s or '').replace('R$', '').replace('%', '').replace(' ', '').replace('\xa0', '')
    if not s or s == '-':
        return None
    if ',' in s:
        s = s.replace('.', '').replace(',', '.')
    try:
        return float(s)
    except ValueError:
        return None


def pct(s):
    v = num(s)
    return None if v is None else v / 100


def norm(n):
    t = unicodedata.normalize('NFKD', str(n)).encode('ascii', 'ignore').decode().lower()
    t = re.split(r'\s(?:cor|tamanho|tamanho do quadro)\s*:', t)[0].split(';')[0]
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()


def data(s):
    try:
        return datetime.datetime.strptime(str(s).strip(), '%d/%m/%Y').date()
    except ValueError:
        return None


def br(v, d=2):
    return f'{v:,.{d}f}'.replace(',', '#').replace('.', ',').replace('#', '.')


def ehpneu(nome):
    n = norm(nome)
    return 'pneu' in n and not re.match(r'^(fita|selante)', n)


ctl, base, ml, sh, st, rb, calc = (L(x) for x in ('ctl', 'base', 'ml', 'shopee', 'site', 'rebate', 'calc'))

# CONTROLE por SKU
cs = {}
for r in ctl[1:]:
    sku = g(r, 2).strip()
    if sku and num(g(r, 11)) and sku not in cs:
        cs[sku] = r
csz = {k.lstrip('0'): v for k, v in cs.items()}

# Shopee por nome (1a linha vale)
shp = {}
for r in sh[1:]:
    n, p = norm(g(r, 0)), num(g(r, 8))
    if n and p and n not in shp:
        shp[n] = r
# Site por nome
sitp = {}
for r in st[1:]:
    n, p = norm(g(r, 0)), num(g(r, 9))
    if n and p and n not in sitp:
        sitp[n] = r
# Rebates: por SKU, linha mais recente (ordem da aba) com cálculo; e MLB -> SKU
MESES = {'JANEIRO': 1, 'FEVEREIRO': 2, 'MARCO': 3, 'MARÇO': 3, 'ABRIL': 4, 'MAIO': 5, 'JUNHO': 6, 'JULHO': 7,
         'AGOSTO': 8, 'SETEMBRO': 9, 'OUTUBRO': 10, 'NOVEMBRO': 11, 'DEZEMBRO': 12}
rbs, mlb2sku = {}, {}
for i, r in enumerate(rb[1:], 2):
    sku = g(r, 3).strip()
    mlb = re.sub(r'\D', '', g(r, 5))
    if sku and mlb:
        mlb2sku[mlb] = sku
    vv = num(g(r, 13))
    if sku and vv and num(g(r, 9)) is not None:
        rbs[sku] = (i, r)  # a última fica
# ML: por nome e por MLB; vigente = promoção ativa no prazo, senão preço atual; prefere Clássico
mlp, mlm = {}, {}
for r in ml[1:]:
    n = norm(g(r, 1))
    if not n:
        continue
    atual, promo = num(g(r, 5)), num(g(r, 7))
    ini, fim = data(g(r, 8)), data(g(r, 9))
    ativa = g(r, 11).strip().lower() == 'ativa' and promo and (not ini or ini <= HOJE) and (not fim or HOJE <= fim)
    p = promo if ativa else atual
    if not p:
        continue
    tipo = 'Clássico' if g(r, 2).strip().lower().startswith('cl') else 'Premium'
    cand = (0 if tipo == 'Clássico' else 1, p, tipo, bool(ativa), g(r, 13).strip(), g(r, 12).strip())
    if n not in mlp or cand < mlp[n]:
        mlp[n] = cand
    mlb = re.sub(r'\D', '', g(r, 13))
    sku = mlb2sku.get(mlb)
    if sku and (sku not in mlm or cand < mlm[sku]):
        mlm[sku] = cand
# Cálculo de margem ML por nome e plataforma
calcp = collections.defaultdict(dict)
for r in calc[1:]:
    n, v = norm(g(r, 0)), num(g(r, 9))
    if n and v and g(r, 3).strip():
        calcp[n][g(r, 3).strip()] = r


def acha(n, base):
    if n in base:
        return base[n]
    m = difflib.get_close_matches(n, list(base.keys()), n=1, cutoff=0.93)
    return base[m[0]] if m else None


TT_TAX = lambda nome: 0.153 if ehpneu(nome) else 0.073
out, cnt = [], collections.Counter()
for b in base[1:]:
    pid, nome, sku = g(b, 0).strip(), g(b, 2).strip(), g(b, 10).strip()
    if not pid:
        continue
    c = cs.get(sku) or csz.get(sku.lstrip('0'))
    obs = []
    if not c:
        out.append([nome, pid, sku, None, None, None, None, None, None, '', None, None, None, None, 'SKU não está no CONTROLE'])
        cnt['sem_ctl'] += 1
        continue
    custo = num(g(c, 4))
    tt = num(g(c, 30)) or num(g(c, 11))
    mtt = (num(g(c, 31)) / 100) if num(g(c, 30)) and num(g(c, 31)) is not None else pct(g(c, 12))
    if not num(g(c, 30)):
        obs.append('TikTok: preço do CONTROLE (SKU fora da PROMOÇÕES)')
    al = TT_TAX(g(c, 1))
    n = norm(g(c, 1))
    nb = norm(nome)
    # Shopee
    s = acha(n, shp) or acha(nb, shp)
    vs = ms = None
    if s:
        vs, ms = num(g(s, 8)), pct(g(s, 9))
        imp = num(g(s, 4))
        if imp and vs:
            a = imp / vs
            if abs(a - al) > 0.005:
                obs.append(f'Shopee: imposto {br(a*100,1)}% (TikTok {br(al*100,1)}%)')
        dv = num(g(s, 6))
        if dv and dv > 0.5:
            obs.append(f'Shopee: Devolução Fácil R$ {br(dv)}')
        if g(s, 10).strip():
            obs.append('Shopee OBS: ' + g(s, 10).strip()[:80])
        cnt['shopee'] += 1
    # ML
    m = mlm.get(sku) or acha(n, mlp) or acha(nb, mlp)
    vm = mm = None
    tipo = ''
    if m:
        vm, tipo = m[1], m[2]
        rr = rbs.get(sku)
        cr = acha(n, calcp) or acha(nb, calcp)
        par = None
        if rr:
            r = rr[1]
            vv = num(g(r, 13))
            par = (num(g(r, 9)) / vv, num(g(r, 10)) / vv, num(g(r, 11)) or 0, 'Rebates ' + g(r, 0).strip().title())
        elif cr:
            r = cr.get('ML CLASSICO' if tipo == 'Clássico' else 'ML PREMIUM') or list(cr.values())[0]
            vv = num(g(r, 9))
            par = ((num(g(r, 5)) or 0) / vv, (num(g(r, 6)) or 0) / vv, num(g(r, 7)) or 0, 'Cálculo de Margem 0203')
        if par and custo:
            tx, ia, fr = par[0], par[1], par[2]
            mm = 1 - (custo + vm * (tx + ia) + fr) / vm
            if abs(ia - al) > 0.005:
                obs.append(f'ML: imposto {br(ia*100,1)}% (TikTok {br(al*100,1)}%)')
            obs.append(f'ML: taxa {br(tx*100,1)}% + frete R$ {br(fr)} da aba {par[3]}')
        elif custo:
            bike = re.search(r'bicicleta|triciclo|balance', n)
            tx = 0.115 if tipo == 'Clássico' else 0.165
            fr = 6.5 if vm < 79 else (107.05 if bike else (24.65 if vm < 200 else 26.25))
            ia = 0.14 if ehpneu(g(c, 1)) else 0.073
            mm = 1 - (custo + vm * (tx + ia) + fr) / vm
            if abs(ia - al) > 0.005:
                obs.append(f'ML: imposto {br(ia*100,1)}% (TikTok {br(al*100,1)}%)')
            obs.append(f'ML: margem estimada (taxa {br(tx*100,1)}% + frete R$ {br(fr)})')
        if rr and rr[1][1].strip().lower().endswith('aprovado') and 'não' not in rr[1][1].lower():
            r = rr[1]
            reb = num(g(r, 15))
            if reb:
                obs.append(f'ML: rebate R$ {br(reb)} ({g(r,0).strip().title()}, {g(r,1).strip()})')
        cnt['ml'] += 1
    # Site
    t = acha(n, sitp) or acha(nb, sitp)
    vt = mt = None
    if t:
        vt, mt = num(g(t, 9)), pct(g(t, 10))
        imp = num(g(t, 7))
        if imp and vt and abs(imp / vt - al) > 0.005:
            obs.append(f'Site: imposto {br(imp/vt*100,1)}% (TikTok {br(al*100,1)}%)')
        if g(t, 21).strip():
            obs.append('Site OBS: ' + g(t, 21).strip()[:80])
        cnt['site'] += 1
    dsh = round(tt - vs, 2) if vs else None
    dml = round(tt - vm, 2) if vm else None
    out.append([nome, pid, sku, tt, mtt, vs, ms, vm, mm, tipo, vt, mt, dsh, dml, ' | '.join(obs)])
    cnt['tt'] += 1
json.dump(out, open(f'{D}/dif.json', 'w'), ensure_ascii=False)
print(len(out), dict(cnt))
