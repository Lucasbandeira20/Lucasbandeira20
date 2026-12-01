import json, sys, collections
F = sys.argv[1]
c = json.load(open(F + '/carga.json')); A = json.load(open(F + '/analise_pos.json'))['values']
def num(x):
    try: return float(x)
    except: return 0.0
def k(s):
    s = str(s).strip().lstrip("'")
    try: return str(int(s))
    except: return s
m = c['skumap']
ak = {}
for i, r in enumerate(A[1:], start=2):
    r = r + [''] * 30; ak[(r[1].lstrip("'"), k(r[5]))] = i
def dmy(s): s = str(s); return s[8:10] + '/' + s[5:7] + '/' + s[0:4]
# transfers
pag = sorted(c['pag'].items(), key=lambda x: x[1][0], reverse=True)
soma = collections.defaultdict(float)
for d in c['inc']: soma[d['ID do pagamento']] += num(d['Valor total a ser liquidado'])
T = [[dmy(v[0]), "'" + pid, round(v[1], 2), round(soma[pid], 2)] for pid, v in pag]
# onde está o dinheiro (onhold)
oh = collections.defaultdict(lambda: [0.0, 0])
for d in c['onh']:
    oh[d['Motivos de não liquidação']][0] += num(d['Valor estimado a ser liquidado']); oh[d['Motivos de não liquidação']][1] += 1
# exceções do income: ajustes, pedidos fora da ANÁLISE, pedidos com valor que não bate
ex = []
for d in c['inc']:
    t = d['Tipo de transação']; v = round(num(d['Valor total a ser liquidado']), 2)
    if t != 'Pedido':
        ex.append(["'" + str(d['ID do pedido relacionado'] if d.get('ID do pedido relacionado') not in (None, '/') else d['ID do pedido/ajuste']), '', t, dmy(d['Data do demonstrativo']), v, str(d.get('Motivo do ajuste') or t)]); continue
    key = (str(d['ID do pedido/ajuste']), k(m.get(str(d['ID do SKU']), '?')))
    if key not in ak:
        ex.append(["'" + key[0], key[1], 'Pedido cancelado/devolvido (fora da ANÁLISE)', dmy(d['Data do demonstrativo']), v, 'Cobrança/estorno de pedido que não entrou na ANÁLISE (cancelado antes de ser analisado)'])
ex = [e for e in ex if abs(e[4]) > 0.004]
print('transfer', len(T), 'total', round(sum(t[2] for t in T), 2), 'dif', [t for t in T if abs(t[2] - t[3]) > 0.01])
print({kk: (round(v[0], 2), v[1]) for kk, v in oh.items()})
print('exceções', len(ex), 'soma', round(sum(e[4] for e in ex), 2), collections.Counter(e[2] for e in ex))
json.dump({'T': T, 'oh': oh, 'ex': ex}, open(F + '/conc.json', 'w'), ensure_ascii=False)
