import json,re,sys
d=[]
for i in range(4): d+=json.load(open(f'ch{i}.json'))
mes={'Janeiro':'jan','Fevereiro':'fev','Março':'mar','Abril':'abr','Maio':'mai','Junho':'jun','Julho':'jul','Agosto':'ago','Setembro':'set','Outubro':'out','Novembro':'nov','Dezembro':'dez'}
out=[];skus=[]
for r in d:
    parts=r[14].split(' | ') if r[14] else []
    imp=[];res=[]
    for p in parts:
        m=re.match(r'(Shopee|ML|Site): imposto ([\d,]+)% \(TikTok ([\d,]+)%\)',p)
        if m: imp.append(f"{m.group(1)} {m.group(2).replace(',0','')}%"); tt=m.group(3); continue
        m=re.match(r'ML: margem estimada',p)
        if m: res.append('ML: margem estimada'); continue
        m=re.match(r'ML: taxa ([\d,]+)% \+ frete R\$ ([\d,]+) da aba (Rebates|Cálculo de Margem 0203) ?(\w*)',p)
        if m:
            src='Rebates '+mes.get(m.group(4),m.group(4)) if m.group(3)=='Rebates' else 'Cálculo 0203'
            res.append(f"ML: taxa {m.group(1)}% + frete {m.group(2)} ({src})"); continue
        m=re.match(r'ML: rebate R\$ ([\d,]+) \((\w+), .*\)',p)
        if m: res.append(f"ML: rebate R$ {m.group(1)} ({mes.get(m.group(2),m.group(2))})"); continue
        if p.startswith('TikTok: preço do CONTROLE'): res.insert(0,'TikTok: preço do CONTROLE (fora da PROMOÇÕES)'); continue
        res.append(p)
    if imp: res.insert(0,f"Imposto ≠ TikTok {tt}%: "+', '.join(imp))
    out.append(r[3:14]+[' | '.join(res)]); skus.append(r[2].lstrip("'"))
json.dump(skus,open('skus.json','w'))
n=len(out); step=300
for k in range(0,n,step):
    s=json.dumps(out[k:k+step],ensure_ascii=False,separators=(',',':'))
    open(f'v{k//step}.json','w').write(s); print(k,len(s))
