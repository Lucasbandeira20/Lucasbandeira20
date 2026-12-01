import json, sys, collections, re
F = sys.argv[1]
c = json.load(open(F + '/carga.json')); A = json.load(open(F + '/analise.json'))['values']
def num(x):
    try: return float(x)
    except: return 0.0
def brl(s):
    s = str(s or '').replace('R$', '').replace('.', '').replace(',', '.').strip()
    try: return float(s)
    except: return 0.0
def k(s):
    s = str(s).strip().lstrip("'")
    try: return str(int(s))
    except: return s
m = c['skumap']
def fees(d):
    com = -num(d.get('Tarifa de comissão da plataforma')); serv = -num(d.get('Taxas de serviço'))
    sfp = -num(d.get('Taxa de serviço do SFP')); aff = -num(d.get('Comissões de afiliados'))
    tot = -num(d.get('Taxas e impostos')); imp = -num(d.get('Impostos'))
    item = serv - sfp
    outros = tot - com - serv - aff - imp
    return [com, sfp, item, aff, outros + imp]
inc = collections.defaultdict(list)
for d in c['inc']:
    if d['Tipo de transação'] == 'Pedido': inc[(str(d['ID do pedido/ajuste']), k(m.get(str(d['ID do SKU']), '?')))].append(d)
onh = collections.defaultdict(list)
for d in c['onh']: onh[(str(d['ID do pedido/ajuste']), k(m.get(str(d['ID do SKU']), '?')))].append(d)
lab = {'Aguardando entrega': 'A RECEBER (aguardando entrega)', 'Pedido entregue e aguardando liquidação': 'A RECEBER (entregue, aguarda 7 dias)', 'Aguardando a conclusão do reembolso/devolução': 'DEVOLUÇÃO EM ANDAMENTO'}
out = []; cnt = collections.Counter(); alert = []
for i, r in enumerate(A[1:], start=2):
    r = r + [''] * (22 - len(r))
    ped, sku, D = r[1].lstrip("'"), k(r[5]), r[3]
    zer = D.startswith('CANCELADO') or D.startswith('DEVOLVIDO')
    key = (ped, sku)
    if key in inc:
        ds = inc[key]; tot = [round(sum(fees(d)[j] for d in ds), 2) for j in range(5)]
        val = sum(num(d['Valor total a ser liquidado']) for d in ds)
        dt = max(str(d['Data do demonstrativo']) for d in ds)
        refund = sum(num(d.get('Reembolsos de produtos')) for d in ds)
        if zer:
            cnt['inc_zerada'] += 1; out.append(None); continue
        if abs(val) < 0.005 and refund < 0:
            cnt['inc_cancel_mas_ativa'] += 1; alert.append((i, ped, sku, D, 'income zerado/reembolsado')); out.append(None); continue
        nd = 'PAGO ' + dt[8:10] + '/' + dt[5:7]
        out.append([i, nd] + tot); cnt['pago'] += 1
    elif key in onh:
        ds = onh[key]; tot = [round(sum(fees(d)[j] for d in ds), 2) for j in range(5)]
        if zer: cnt['onh_zerada'] += 1; out.append(None); continue
        nd = lab.get(ds[0]['Motivos de não liquidação'], ds[0]['Motivos de não liquidação'])
        out.append([i, nd] + tot); cnt['onhold'] += 1
    else:
        cnt['sem_extrato' if not zer else 'zerada_sem_extrato'] += 1; out.append(None)
        if not zer and not D.startswith('ESTIMADO'): alert.append((i, ped, sku, D, 'tinha situação financeira e sumiu'))
print(cnt); print('alertas', len(alert)); [print(a) for a in alert[:20]]
json.dump([o for o in out if o], open(F + '/analise_fin.json', 'w'), ensure_ascii=False)
# unmatched financial keys
ak = {(r[1].lstrip("'"), k(r[5])) for r in A[1:] if len(r) > 5}
ui = [kk for kk in inc if kk not in ak]; uo = [kk for kk in onh if kk not in ak]
print('income sem linha na ANÁLISE', len(ui), ui[:8]); print('onhold sem linha na ANÁLISE', len(uo), uo[:8])
