import openpyxl, json, csv, sys, collections
F = sys.argv[1]; CSV = sys.argv[2]
def num(x):
    try: return float(x)
    except: return 0.0
def load_income(p):
    wb = openpyxl.load_workbook(p, data_only=True)
    ws = wb['Detalhes do pedido']
    rows = [r for r in ws.iter_rows(values_only=True) if any(c not in (None, '') for c in r)]
    h = list(rows[0]); return [dict(zip(h, r)) for r in rows[1:]]
inc = {}
for p in [F + '/6dca0d95-income_20261201160849UTC-3.xlsx', F + '/1b58fb5c-income_20261201160923UTC-3.xlsx']:
    for d in load_income(p):
        k = (d['ID do demonstrativo'], d['Tipo de transação'], d['ID do pedido/ajuste'], d['ID do SKU'])
        if k not in inc: inc[k] = d
inc = list(inc.values())
wb = openpyxl.load_workbook(F + '/20c7e2bc-onhold_20261201161059UTC-3.xlsx', data_only=True)
rows = [r for r in wb.worksheets[0].iter_rows(values_only=True)]
hi = [i for i, r in enumerate(rows) if r and r[0] == 'Tipo de transação'][0]
h = list(rows[hi]); onh = [dict(zip(h, r)) for r in rows[hi + 1:] if r and r[0]]
# sku id -> seller sku
m = {}
with open(CSV, encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        if r.get('SKU ID') and r.get('Seller SKU'): m[r['SKU ID'].strip()] = r['Seller SKU'].strip()
pag = {}
for p in [F + '/6dca0d95-income_20261201160849UTC-3.xlsx', F + '/1b58fb5c-income_20261201160923UTC-3.xlsx']:
    ws = openpyxl.load_workbook(p, data_only=True)['Pagamentos']
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if r and r[1]: pag[r[1]] = (r[0], num(r[2]))
json.dump({'inc': inc, 'onh': onh, 'skumap': m, 'pag': pag}, open(F + '/carga.json', 'w'), ensure_ascii=False, default=str)
print('income', len(inc), collections.Counter(d['Tipo de transação'] for d in inc))
print('onhold', len(onh), collections.Counter(d['Tipo de transação'] for d in onh), collections.Counter(d['Motivos de não liquidação'] for d in onh))
print('skumap', len(m), 'pagamentos', len(pag), round(sum(v[1] for v in pag.values()), 2))
# check fee composition
bad = 0
for d in inc:
    t = num(d.get('Taxas e impostos'))
    s = sum(num(d.get(c)) for c in ['Tarifa de comissão da plataforma', 'Taxas de serviço', 'Impostos', 'Comissões de afiliados', 'Taxa de anúncio de GMV Max'])
    if abs(t - s) > 0.01: bad += 1
print('taxas != soma (comissao+servicos+impostos+afiliados+gmv):', bad)
# statement totals check
st = collections.defaultdict(float)
for d in inc: st[d['ID do pagamento']] += num(d['Valor total a ser liquidado'])
dif = [(k, round(st[k], 2), v[1]) for k, v in pag.items() if abs(st[k] - v[1]) > 0.01]
print('pagamentos que não batem com soma dos pedidos:', len(dif), dif[:5])
