# Precificação e promoções TikTok Shop (Avelar Shop)

Fonte principal das regras: aba **REGRAS E PROCESSO TIKTOK** da planilha abaixo. Leia-a antes de começar e mantenha as duas cópias iguais.

## Planilha

- **CALCULO DE MARGEM CLAUDE 03/10/2026**
- ID: `1ZpeObRddsYOU6lphQaRuH2j4O_dgEzCUdV4ODTxst9w`
- Locale pt-BR: fórmulas usam `;` e vírgula decimal.
- Nunca altere as abas de Mercado Livre e Shopee. Trabalhe só nas abas do TikTok.
- Antes de qualquer mudança grande, mostre o plano ao usuário. Ele costuma pedir "analisa e me fala primeiro".

| Aba | sheetId | Uso |
|---|---|---|
| CONTROLE ANÚNCIOS TIKTOKSHOP 03.10 | 236203424 | Cálculo de margem e preço de todos os produtos. Chave: SKU Bling (col. C) |
| BASE PRODUTOS TIKTOK | 1703248089 | Produtos já anunciados no TikTok |
| PROMOÇÕES TIKTOK | 293760526 | Arquivo de upload de promoção |
| REGRAS E PROCESSO TIKTOK | 738877884 | Regras e histórico |
| Regra Especial Shopee AGO2026 | 1761605422 | Referência principal de preço Shopee |
| CAMPANHAS TIKTOK | 1765579766 | Seleção de produtos para campanhas com cupom (análise, não altera o CONTROLE) |
| ANÁLISE MARGEM VENDAS TIKTOK | 1935682352 | Margem real de cada venda × CONTROLE |
| CONCILIAÇÃO FINANCEIRA TIKTOK | 2026100801 | Resumo, transferências e repasse pedido a pedido |
| GMV MAX TIKTOK | 2026100802 | Margem dos produtos da campanha GMV Max (análise, não altera o CONTROLE) |
| CAMPANHAS 11.11 e 12.12 (antiga 11.11-PROMO) | 2026111101 | Margem dos itens das campanhas 11.11/12.12 × CONTROLE e status de cada SKU na campanha (análise, não altera o CONTROLE) |
| RESUMO DIÁRIO TIKTOK | 2026112502 | Números de cada rotina da madrugada (canais, novos, custos, PROMOÇÕES, pedidos) |
| PRODUTOS NOVOS FORA DO TIKTOK | 2026112503 | Lista reescrita toda madrugada (aba Produtos Novos do comercial × TikTok) |
| PNEUS CONTROLE DE ANÚNCIOS TIKTOK | 2026120901 | Simulação dos 177 SKUs de pneu do TikTok com imposto de 15,3% (ordem de lote da PROMOÇÕES; preço que estava × preço novo; status na campanha 12.12). Só análise até o usuário autorizar a troca no CONTROLE/PROMOÇÕES |
| CAMPANHA IMBATÍVEL - 28/02 | 2026121001 | Só os SKUs ativos na campanha "Preço Imbatível" (13/07/2026 a 28/02/2027): 389 SKUs / 222 produtos (379 conferidos com o prefill_template_10 + 10 recomendados ativados à mão), com margem, estoque e prioridade (análise, não altera o CONTROLE) |
| Conf. Campanha | 456561234 | Todo SKU inscrito em campanha (servidor, API do TikTok, 5h30 e 14h30): D SKU, G preço na campanha, J campanha, K situação, L data final. Alimenta a conferência da ANÁLISE |
| Sugest. Campanha | 1812796096 | SKUs elegíveis fora da campanha (servidor) |
| DIF_CANAIS | 2026121101 | Preço e margem por canal (TikTok, Shopee, ML, Site parcelado) de todos os SKUs do TikTok, com diferenças em R$ e observação (análise, valores; não altera o CONTROLE) |
| HISTÓRICO CUSTO TIKTOK | 2026112501 | Log da rotina diária de custo (B2 = última execução, D2 = situação; dados a partir da linha 5) |

### Aba CONTROLE ANÚNCIOS TIKTOKSHOP 03.10

Fica dentro da tabela "TABELA TIKTOKSHOP_2".

| Coluna | Conteúdo |
|---|---|
| A | FEITO (caixinha) |
| B | Produto |
| C | SKU, em texto |
| D | Tipo |
| E | Custo |
| F | Plataforma |
| G | Tarifa |
| H | Taxa |
| I | Imposto |
| J | Frete 6% |
| K | Custo total |
| L | **Valor de venda** |
| M | Margem |
| N | Preço cheio (Bling) |
| O | Desconto R$ |
| P | TT x ML |
| Q | TT x Shopee |
| R | Vencimento |
| S | Loja |
| T | OBS |
| U | Afiliados -8% |
| V | Margem afiliados |
| W | Preço sugerido |
| X | Margem alvo |
| Y | Análise |
| Z | Preço ML (ref) |
| AA | Preço Shopee (ref) |
| AC | Custo anterior (antes da atualização de 24/11/2026), só nos SKUs que mudaram |
| AD | Variação do custo R$ (ARRAYFORMULA em AD2) |
| AE | Preço na PROMOÇÕES (pelo SKU, ARRAYFORMULA) |
| AF | Margem na promoção em % com o custo atual (ARRAYFORMULA) |
| AG | Alerta: custo subiu e margem < 10% no CONTROLE ou na promoção (só texto; o preenchimento vermelho foi retirado a pedido em 24/11) |
| AH | LOTE / CAMPANHA NO TIKTOK, puxado da col. O da PROMOÇÕES pelo SKU (ARRAYFORMULA em AH2); "NÃO ESTÁ NA PROMOÇÕES" se o SKU não está lá |

- AC:AG ficam fora da tabela. A aba tem um **filtro do usuário na coluna B**: `repeatCell` e `copyPaste` só atingem as linhas visíveis. Para colunas inteiras, use uma ARRAYFORMULA na linha 2 ou `update_formulas`/`updateCells` (estes gravam em linhas ocultas).

- Linhas laranja são divisórias.
- Faixas amarelas separam os lotes de produtos criados: linha 414 (20 produtos de 06/10/2026 14:15), linha 435 (134 produtos do lote 06/10/2026 22:35, linhas 436 a 569) linha 570 (430 produtos do lote 07/10/2026 13:42, linhas 571 a 1000) linha 1001 (188 produtos do lote 07/10/2026 18:44, linhas 1002 a 1189) e linha 1190 (12 produtos do lote 07/10/2026 23:39, linhas 1191 a 1202). A tabela vai até a linha 1281: expanda antes de um lote grande.
- Kits (ex.: "Par de pneus"): a coluna OBS (T) registra a composição usada no custo.
- Cores da margem (col. M): vermelho abaixo de 10%, amarelo de 10% a 15%, verde a partir de 15%.

### Aba BASE PRODUTOS TIKTOK

- É uma cópia do arquivo `all_information_template` do TikTok Seller Center, sem descrição, quantidade e colunas de imagem.
- A = ID do produto, G = ID do SKU, K = SKU do vendedor (= SKU Bling). Os três ficam em texto, porque os IDs têm 19 dígitos.
- U = linha no CONTROLE. A fórmula compara com `VALUE()`, porque o SKU pode vir com zero à esquerda.
- V = DATA E HORA DE ENTRADA, no formato dd/mm/aaaa hh:mm. SKUs que entram na mesma planilha recebem a mesma data e hora.
- Cada lote novo recebe uma cor de fundo diferente (o lote de 06/10/2026 22:35 é azul claro, linhas 163 a 377; o de 07/10/2026 13:42 é verde claro, linhas 378 a 867; o de 07/10/2026 18:44 é lilás, linhas 868 a 1107; o de 07/10/2026 23:39 é pêssego, linhas 1108 a 1131).

### Aba PROMOÇÕES TIKTOK

- Segue o modelo `FixedPriceWithSKU`.
- A = Product_id, B = SKU_id, C = Preço da oferta em texto com **ponto** (ex.: `35.90`).
- D e E ficam vazias, só com o cabeçalho.
- Sempre **valores colados, nunca fórmula**.
- As colunas G a M são só conferência. A coluna N é a DATA E HORA DE ENTRADA, igual à da BASE.
- O Excel enviado ao usuário tem apenas A a E, montado sobre o modelo original.

### Aba CAMPANHAS TIKTOK

- Só análise. **Nunca altere o CONTROLE** por causa de campanha: os preços oficiais ficam lá.
- C2 = desconto da campanha (hoje 5%). Preço campanha = ROUNDDOWN(preço hoje × (1 − C2); 2). As margens são fórmulas, iguais às do CONTROLE.
- **Estoque vem antes da análise.** Para qualquer lista de campanha, consulte primeiro o estoque no Bling (`listProducts` com `codigos`, field `estoque` → `saldoVirtualTotal`). SKU com estoque 0 não entra na campanha. Ordene a lista pelo **maior estoque**. **SKU que não volta na consulta não é estoque 0**: reconsulte em lotes de 50 com `criterio` 5 e depois `criterio` 3 (inativos) até todos voltarem (erro de 10/12/2026: 528 SKUs ausentes foram tratados como sem estoque, entre eles 013901, 22796, 8454, 23560 e 22785).
- Pares e kits (formato "E") têm estoque virtual, calculado pelos pneus avulsos. Pares que usam o mesmo pneu dividem esse estoque.
- Lista atual (escolhida pelo usuário em 08/10/2026): linhas 6 a 37, com 32 SKUs ordenados por estoque (19572 e 19579 retirados a pedido). Os SKUs com estoque 0 (004460 e 22812) foram retirados. Col. P = estoque Bling. Col. Q = DATA E HORA DE ENTRADA na campanha (dd/mm/aaaa hh:mm; o lote atual é 08/10/2026 10:19). Itens que entrarem juntos recebem a mesma data e hora.
- **Inscrição na campanha:** use o arquivo que o TikTok gera no painel (`..._batch_campaign_template_*.xlsx`), **com o mesmo nome e o mesmo formato**. Ele vem com todos os SKUs ativos e com o preço sugerido (preço atual − R$ 0,50) nas colunas de cada campanha. Apague as linhas que não entram e troque só os preços das colunas de campanha (texto com ponto). Não mexa no resto. Feito em 08/10/2026: 32 SKUs nas duas campanhas 10.10 (Flash Sale e Monthly Sale).
- Preço hoje e custo são cópia do CONTROLE em 08/10/2026. Col. O = linha no CONTROLE.

### Aba ANÁLISE MARGEM VENDAS TIKTOK

- Uma linha por pedido (enviados + a enviar), em ordem de data. Dados colados dos relatórios do TikTok; o resto é fórmula.
- **Comando `/tiktok-pedidos`** (`.claude/skills/tiktok-pedidos/`): quando o usuário mandar o relatório `Todos_pedido-*.xlsx` (mês completo ou parcial), adiciona só os pedidos novos **na ANÁLISE**, atualiza o status (col. C) e marca cancelados/devolvidos (D = CANCELADO / DEVOLVIDO, qtd e valores zerados). **O relatório de pedidos é só de vendas: nunca grave nada na CONCILIAÇÃO com ele.** Pedidos novos ficam com D = "ESTIMADO (sem extrato)" e N, O, P como fórmula pela regra; ao receber income/onhold, trocar pelos valores reais.
- A data | B pedido (texto) | C status | D situação financeira | E produto | F SKU | G qtd | H custo **na data da venda** (`=INDEX(AF:AF;ROW())`; col. AF = MAP sobre o HISTÓRICO CUSTO TIKTOK: custo anterior à primeira mudança depois da venda, senão custo atual do CONTROLE; não muda retroativo) | I preço cheio | J desconto loja | K **valor de venda** (= I − J) | L desconto TikTok (pago pela plataforma, não entra na margem) | M pago pelo cliente | N comissão | O frete SFP 6% | P taxa por item | Q afiliados | R outras taxas | S imposto (7,3%; pneus 15,3%) | T custo produto | U custo total | V repasse TikTok | W **margem real** | X lucro | Y linha no CONTROLE | Z preço CONTROLE | AA margem CONTROLE | AB conferência do preço (valor: o robô congela a AG quando o pedido entra; recalculada em 12/12/2026; col. AG = MAP: IGUAL AO PAINEL / IGUAL AO PREÇO DE CAMPANHA (nome da campanha da aba Conf. Campanha, pelo SKU e preço ±R$ 0,02; depois CAMPANHAS 11.11 e 12.12 e 10.10) / ATENÇÃO vendeu no preço de campanha com o item pausado / ABAIXO DOS 2 PREÇOS / ACIMA DO PAINEL; cores: verde = painel, azul = campanha, vermelho = abaixo ou ATENÇÃO, roxo = acima) | AC motivo (fórmula nas linhas novas) | AD produto no GMV Max (SIM) | AE alíquota do imposto considerada (S ÷ K, ARRAYFORMULA em AE2: 7,3%; pneus 15,3% nos pedidos novos desde 09/12/2026) | AF custo na data da venda (MAP) | AG conferência (MAP) | AH nome da campanha em que a venda bateu (ARRAYFORMULA sobre a AG).
- A coluna "DIF. MARGEM (p.p.)" (antiga AB) foi excluída em 09/12/2026 a pedido do usuário; as colunas seguintes andaram uma letra para a esquerda (registros antigos abaixo citam as letras da época).
- Cores da margem (W e AA) iguais às do CONTROLE.

### Aba CONCILIAÇÃO FINANCEIRA TIKTOK

- Linhas 4 a 21: resumo das vendas (fórmulas sobre a ANÁLISE). Linhas 23 a 31: onde está o dinheiro (transferido, a receber, em devolução, sem extrato).
- Linhas 33 a 89: transferências do TikTok (aba Pagamentos do income, 55 em 01/12/2026) × soma dos pedidos do pagamento (D = valor calculado pelo income). Col. G = caixinha para conferir no extrato do banco. B24 (já transferido) = SUM(C35:C89).
- Linhas 91 a 198: ajustes do TikTok com valor (reembolso de logística de pacote perdido, reembolso da plataforma) e cobranças de pedidos cancelados que não estão na ANÁLISE. E91 = soma. F = linha na ANÁLISE.
- **Desde 01/12/2026 o pedido a pedido fica na ANÁLISE** (col. D = PAGO dd/mm / A RECEBER / DEVOLUÇÃO EM ANDAMENTO; N:R = taxas reais), e não mais na CONCILIAÇÃO (o bloco antigo, linhas 44 a 404, saiu). B25:C27 = valores do onhold (colados); B30 = soma da col. V da ANÁLISE; B31 = diferença explicada em C31.
- **Só é preenchida com os demonstrativos financeiros** (income por pedido + onhold). Ao receber novos: trocar na ANÁLISE a col. D (situação) e N:R (taxas reais) e reescrever o bloco pedido a pedido e as transferências.
- **Só é preenchida com os demonstrativos financeiros** (income por pedido, income resumo, onhold), nunca com o relatório de pedidos. B30 soma o repasse da ANÁLISE só dos pedidos que estão na conciliação; B31 mostra a diferença (pedidos que a ANÁLISE já marcou como cancelados/devolvidos e o financeiro ainda não).
- Linhas 4 a 21 (resumo das vendas) somam a ANÁLISE inteira, inclusive pedidos ainda sem financeiro.
- **Excel para o financeiro** (só ANÁLISE + CONCILIAÇÃO): **na CONCILIAÇÃO não congele linhas** (o bloco pedido a pedido começa na linha 44 e congelar até ela esconde o resto da tela). Na ANÁLISE, congelar só a linha 1 do cabeçalho é ok.

### Aba GMV MAX TIKTOK

- Só análise. B2 = ROI do anúncio (o usuário trabalha **sempre com ROI 20**), B3 = custo GMV Max = 1 ÷ ROI (5% da venda), B4 = margem mínima (10%).
- M7:N = lista de IDs de produto da campanha GMV Max (enviada pelo usuário em 08/10/2026). A:E puxam da BASE todos os SKUs desses produtos (FILTER).
- F e G = preço e margem do CONTROLE. H = custo GMV Max. I = margem com GMV Max (G − 5 p.p.). J = preço mínimo para 10% com GMV Max. K = situação.
- Com ROI 20, o produto precisa de pelo menos 15% de margem no CONTROLE para ficar no GMV Max. Em 08/10/2026, 47 SKUs ficaram abaixo de 10% (bicicletas Nathor, Caloi Power Rex, Athor Brave Aro 20 e 22 pneus).

### Aba CAMPANHAS 11.11 e 12.12 (antiga 11.11-PROMO)

- **GMV Max fora da análise desta aba desde 09/12/2026** (AE, AC, AD e AG não olham mais o GMV Max; Y, Z e AB ficam só como informação). AF5 = data do status (usada pela conferência da ANÁLISE).
- **Status na campanha (09/12/2026):** arquivo `prefill_template_6` (715 SKUs / 288 produtos inscritos) × `prefill_template_7` (588 SKUs / 206 produtos ativos). Dados nas linhas 7 a 721. AF = ATIVO / PAUSADO (ARRAYFORMULA: Product ID da col. A na lista da col. AH = produtos pausados; comparar com `MATCH("#"&…)`, porque COUNTIF trata os IDs de 19 dígitos como número). AG = ação sugerida (EXCLUIR DA CAMPANHA, ATENÇÃO com GMV Max, PODE ATIVAR, MANTER PAUSADO). AI = alíquota do imposto (7,3%; pneus 15,3%); Q = G × AI e AA/AB (preço mínimo) usam AI. K3:O4 = contagens. Para atualizar, troque a lista da col. AH (e G/J pelo arquivo novo).

- Arquivo do TikTok `Processing_result_Campaign_prefill_template_*.xlsx` (linha 1 = aviso, linha 2 = cabeçalho). **Coluna G = preço da campanha.** D = SKU do vendedor.
- HISTÓRICO CUSTO TIKTOK: as 117 mudanças da atualização de 24/11 (17:51) foram incluídas nas linhas 5 a 121; é a base do custo na data da venda da ANÁLISE. Nunca apague linhas do histórico.
- Linhas 1 a 4: título, fonte e resumo (contagem por situação, margem média ponderada pelas vendas de 30 dias, quantos abaixo do CONTROLE, SKU ID repetido). Cabeçalho na linha 6; dados a partir da linha 7 (714 SKUs, até a 720).
- A:J = dados colados do arquivo (IDs em texto). K:AE = fórmulas: K linha no CONTROLE | L custo | M preço CONTROLE | N margem CONTROLE | O comissão + taxa por item | P frete 6% | Q imposto | R custo total | S lucro | **T margem da campanha** | U dif. preço R$ | V dif. preço % | W dif. margem p.p. | X dif. lucro R$ | Y no GMV Max | Z margem com GMV Max | AA preço mínimo p/ 10% | AB idem com GMV Max | AC folga R$ | AD observação | AE situação.
- Cores da margem (N, T, Z) iguais às do CONTROLE. Linhas 1 a 6 congeladas (e colunas A:D). Filtro no cabeçalho.
- A skill "itens ativação em campanha" só deve ser criada depois que o usuário validar esta aba.

### Aba DIF_CANAIS

- Só análise, valores colados (gerada em 10/12/2026). Linha 1 título, 2 premissas, 3 resumo por canal (fórmulas: margem média simples e nº de SKUs ≥ 20%, 15–20%, 10–15%, < 10% de TikTok, Shopee, ML e Site), 4 em branco, 5 cabeçalho; dados de 6 a 1166 (1.161 SKUs; o usuário reordenou a aba).
- A produto | B ID do produto (texto) | C SKU (texto) | D/E valor e margem TikTok (PROMOÇÕES; senão CONTROLE) | F/G Shopee (Regra Especial) | H/I ML (Controle Promoção ML) | J tipo do anúncio ML | K/L Site parcelado (Controle Promo Site) | M TikTok − menor preço entre Shopee e ML R$ (coluna incluída a pedido em 10/12) | N TikTok − Shopee R$ | O TikTok − ML R$ (M:O positivo = TikTok mais caro, fonte vermelha) | P observação.
- Fontes da planilha do comercial (só leitura). Cruzamento pelo nome normalizado (e MLB → SKU da aba CONTROLE REBATES/OFERTAS).
- Margem ML calculada com o custo do CONTROLE: taxas da aba de rebates, senão Cálculo de Margem 0203, senão estimativa (Clássico 11,5% / Premium 16,5%, frete por faixa, imposto 7,3%; pneus 14%).
- Observação: imposto diferente do TikTok (pneus 15,3% × Shopee 13,9% / ML e Site 14%), parâmetros e rebate do ML, OBS do Site e "CONFERIR" quando o preço de um canal difere mais de 40% do TikTok (30 linhas; provável cruzamento com outro anúncio/kit).
- Scripts em `.claude/dif_canais/` (monta.py, compacta.py).

### Aba CAMPANHA IMBATÍVEL - 28/02

- Só análise. Linhas 1 a 4 = título, regra e resumo; cabeçalho na linha 6; dados de 7 a 395 (só os SKUs ativos na campanha, a pedido do usuário em 10/12/2026), ordenados pela prioridade (AD).
- **Regras da campanha (usuário, 10/12/2026):** sem limite de 100 produtos (corrigido pelo usuário); preço = limite do TikTok (col. F do arquivo) − R$ 0,50, sempre, também nas faixas "<="; nunca ativar SKU com margem < 10%; só SKU com estoque no Bling hoje; "defender ao máximo a margem". Prioridade: recomendados do TikTok → os que venderam na campanha anterior → mais vendidos de Shopee/ML (pendente: o Bling não traz itens dos pedidos pela API; pedir o relatório de vendas por produto).
- A:J = dados do arquivo `Processing_result_Campaign_prefill_template_*` (IDs em texto). B, G, K:X, AB, AC = fórmulas (G = F − 0,5; T = margem; V = preço mínimo p/ 10%; X = status na 11.11/12.12). Y/Z = vendas TikTok (valores). AA = estoque Bling (kits pelo estoque virtual). AD = prioridade (valor). AE = alíquota (ARRAYFORMULA em AE7).
- Para conferir o que está ativo: arquivo `prefill_template_10` (G = "Current campaign price", H = "New campaign price").
- Upload: o mesmo arquivo `Processing_result_Campaign_prefill_template_9.xlsx`, só com as linhas escolhidas e a col. G trocada (texto com ponto). Fail_report do TikTok: col. H = motivo; "somente produtos convidados" = trocar o produto; "já está cadastrado" = já ativo (subir só os SKUs novos).

### Relatórios do TikTok usados

- **income (Detalhes do pedido / Extratos / Pagamentos):** o que já foi liquidado e transferido. O repasse é diário, no fim do dia, para a conta 54.050.***/****-52.
- **onhold:** o que ainda vai entrar (aguardando entrega, ou entregue + 7 dias). Os valores são estimados.
- **Todos_pedido (OrderSKUList):** status de todos os pedidos. Não traz taxas. Tem dados pessoais do cliente: não copiar para a planilha.
- Taxas conferidas em 08/10/2026: comissão 10% (< R$50) ou 6%, SFP 6% e taxa por item R$4 ou R$6 por unidade, iguais à regra do CONTROLE. ICMS e impostos vieram zerados.
- O onhold não tem as colunas "Taxa por item vendido" e "Taxa de anúncio de GMV Max": elas só aparecem somadas em "Taxas e impostos". A diferença entre esse total e o detalhe é o GMV Max (confirmado no painel em 08/10/2026). Na ANÁLISE ela vai na coluna R.

## Regras de preço

- **Custo:** fornecedor **padrão** no Bling (`listProductSuppliers`, `padrao=true`).
- **Kits (composição, formato "E"):** o custo do kit no Bling vem zerado. Use a soma dos componentes (quantidade × custo do fornecedor padrão de cada um) e anote a composição na coluna OBS.
- **Preço cheio:** preço de venda do Bling (`listProducts` → `preco`). É igual ao preço de varejo do TikTok.
- **Preço de venda:** igual ao **menor** preço entre Shopee e Mercado Livre.
  - Shopee: aba Regra Especial. Lojas Avelar 14%; Caloi, Colli, Athor e Tanke 12% + R$12. Para produtos Tanke, usar o menor entre Avelar e a loja Tanke.
  - Mercado Livre: Clássico; se não houver, Premium.
- **Margem mínima:** 10%. Se ficar abaixo no preço do menor canal, sobe para o primeiro preço "redondo" que chega a 10%.
- **Sem referência** em Shopee e ML: margem de 15%.
- **Preços redondos:**
  - abaixo de R$50: final ,90;
  - a partir de R$50: múltiplo de 10 menos 0,01, 0,10, 1,10, 2,10, 4,50 ou 5,10.
- **Variantes** do mesmo produto têm o mesmo preço.
- **Afiliados:** não considerar por enquanto.
- **Taxas TikTok:**
  - comissão abaixo de R$50 = 10% + R$4; a partir de R$50 = 6% + R$6;
  - frete 6% (teto R$50);
  - imposto 7,3%; **pneus 15,3%** desde 09/12/2026 (orientação do contador; nome com "pneu", menos fita/selante). **Regra universal:** vale em todas as abas (CONTROLE col. I = `L*0,153` e AF; CAMPANHAS TIKTOK; CAMPANHAS 11.11 e 12.12 col. AI; GMV MAX col. J; PNEUS) e nos pedidos novos da ANÁLISE (col. S pela regra, col. AF mostra a alíquota). Pedidos antigos ficam com 7,3%. Os outros produtos seguem 7,3%.
  - Margem = 1 − (custo + taxas + imposto + frete) / preço.
- **Promoção:** a oferta precisa ser **menor** que o preço original. Se nem no preço cheio a margem chega a 10%, o SKU fica fora da promoção (ex.: 12022). Se o preço de venda for igual ao cheio, ajuste para margem de 20% (aplicado em 9301, 22309 e 20444).
- **Limite do Bling:** a API tem cota diária (zera à meia-noite) e limite por segundo. Consulte em lotes, com pausas.

## Rotinas agendadas

- **Madrugada, 2h31 (reforço 4h31; mudado em 01/12/2026 para a janela de uso de 5 h terminar antes das 8h), sem navegador:** skill `/tiktok-custo-diario`. Custo no Bling → CONTROLE (E novo, AC anterior; log em HISTÓRICO CUSTO TIKTOK), preços que o usuário mudou à mão no CONTROLE → PROMOÇÕES (C, K, L e P = data da alteração; Excel FixedPriceWithSKU anexado), comparação de preço com Shopee e ML (só percentuais e o porquê; "mesmo preço" = até 1%), produtos novos fora do TikTok (aba PRODUTOS NOVOS FORA DO TIKTOK), pedidos baixados de dia → ANÁLISE, e um e-mail único para lbandeira2029@gmail.com (cc lbandeira2029.cursos@gmail.com). Números do dia na aba RESUMO DIÁRIO TIKTOK.
- **Dia, 10h30 (nova tentativa às 15h), com o computador do usuário ligado — PAUSADA a pedido em 01/12/2026** (o computador não fica disponível para a sessão na nuvem; o usuário manda o CSV de pedidos): skill `/tiktok-relatorios-navegador`. Baixa no Seller Center o relatório de pedidos e o de produtos, reduz sem dados pessoais (`entrada/`), faz commit e push. Se não conseguir, e-mail avisando.
- **8h00 (tarefa "Abrir janela de uso às 8h")**: abre uma conversa nova que só responde OK, para a janela de 5 h começar às 8h.
- As tarefas agendadas disparam dentro da sessão de trabalho do Claude (que tem os conectores Bling, Google Sheets e Gmail).
- **Planilha do comercial "Plano de Ação Avelar Shop"** (`1EFTCnCdn6-r8DRNOW1CrPfmjxE2luqY_kma2H_uI6J8`): **SOMENTE LEITURA, jamais alterar** (outras pessoas trabalham nela). Abas usadas: Produtos Novos, Controle Promoção ML, Regra Especial Shopee AGO2026.
- Nunca alteram preço no CONTROLE (col. L). Depois de uma carga de produtos novos, acrescente os SKUs em `.claude/skills/tiktok-custo-diario/dados/mapa.json`.

## Processo quando chegar uma nova planilha de produtos do TikTok

Use a skill `/tiktok-novos-produtos` (`.claude/skills/tiktok-novos-produtos/`): ela tem o roteiro passo a passo e os scripts (comparação, referências, preços, payloads e Excel). Resumo:


1. Compare com a BASE PRODUTOS TIKTOK pelo ID do SKU e identifique só os SKUs novos.
2. Adicione os novos na BASE com a DATA DE ENTRADA do dia (coluna V). Na PROMOÇÃO, a data vai na coluna N.
3. Para cada SKU novo, verifique se já está no CONTROLE (pelo SKU Bling). Se não estiver:
   - busque o custo (fornecedor padrão) e o preço cheio no Bling;
   - calcule o preço pelas regras acima;
   - crie a linha no CONTROLE, abaixo de uma nova linha divisória amarela.
4. Monte a PROMOÇÃO **só com os SKUs novos**:
   - colunas A a E, valores colados, preço com ponto;
   - gere o Excel no modelo do TikTok.
5. Antes de entregar, confira:
   - oferta menor que o preço original;
   - nenhuma linha sem preço;
   - IDs com 19 dígitos, em texto.
6. Registre o que foi feito no HISTÓRICO da aba REGRAS E PROCESSO TIKTOK.

## Pendências (em aberto)

- **Campanhas (09/12/2026):** 1 SKU ativo abaixo de 10% (23309 Pedivela Nero, 9,61%; mínimo R$ 60,52) e 46 ativos que só ficam abaixo de 10% com GMV Max (44 pneus, 22776 e 18465): decidir se saem do GMV Max ou da campanha. 36 SKUs pausados podem voltar (col. AG = PODE ATIVAR). Um SKU ativo sem nome (`default_product_name`, SKU ID 1737863626140779750, R$ 66,50) precisa ser conferido no painel.

- Regra Especial Shopee tem 9 produtos duplicados com preços diferentes (ex.: Coroa SLX M675 24d R$ 89,00 × R$ 39,90). O usuário precisa dizer qual linha vale. Até lá, vale a primeira linha.
- Kit 3 Pneu Chaoyang Phantom Wet (18280) aparece com estoque de 4.931 no Bling, o que parece erro de cadastro. Precisa ser conferido.
- **GMV Max (anúncios):** cobrança por pedido = (pagamento do cliente + desconto do TikTok) ÷ ROI do anúncio. Apareceu em 08/10 nas bicicletas 23620 (R$ 11,85, ROI 17,5) e 23622 (R$ 10,53, ROI 19,7), cerca de 5% a 5,7% da venda. Não está no CONTROLE. O usuário precisa decidir se o CONTROLE considera esse custo ou se tira do GMV Max os produtos com margem perto de 10%.
- Margem: comissão de afiliado (até 8,5%) não está no CONTROLE e derrubou várias vendas para baixo de 10%. O usuário precisa decidir se o CONTROLE passa a considerar afiliados.
- Atualizar a ANÁLISE e a CONCILIAÇÃO a cada novo download dos relatórios (income, onhold e pedidos). Em 01/12/2026 16:09 todas as linhas com extrato ficaram com taxas reais (income/onhold); só os pedidos novos depois disso ficam estimados. 21627 (vendido em outubro) precisa entrar no CONTROLE.
- Repassar para a PROMOÇÕES os preços que o usuário mudou à mão no CONTROLE (Nathor: bikes Aro 12, triciclos e Balance) e decidir o novo preço dos 9 SKUs em alerta de custo (col. AG do CONTROLE).
- Bikes Nathor Aro 12 Personagens (23636, 23634, 23631) vendidas a R$ 210,29–210,72 (15% abaixo do CONTROLE de R$ 247,90) em 66 pedidos de novembro, com margem estimada de −2,2%. Confirmar com o usuário de onde vem esse desconto.
- Bicicletas Nathor vendidas a R$ 197,51 (5% abaixo do CONTROLE) e R$ 207,40 (− R$ 0,50) entre 09/10 e 13/10, com margem de 6,4% e 9,9%. Elas não estão na lista da CAMPANHAS TIKTOK: confirmar com o usuário de onde veio esse desconto.

## Histórico

- **06/10/2026:**
  - Base criada com 161 SKUs (109 produtos).
  - 20 SKUs que não estavam no CONTROLE foram criados (linhas 415 a 434).
  - Promoção gerada com os 161 SKUs.
  - SKU 9301 ajustado para R$ 35,90 (20% de margem).
- **06/10/2026 22:35 (2ª carga):**
  - 215 SKUs novos na BASE (linhas 163 a 377, fundo azul).
  - 81 já estavam no CONTROLE. Os outros 134 foram criados (linhas 436 a 569, abaixo da faixa amarela 435); 44 deles são kits com custo pela composição.
  - Promoção e Excel só com os 215 novos (PROMOÇÕES, linhas 163 a 377).
- **07/10/2026 13:42 (3ª carga):**
  - 490 SKUs novos na BASE (linhas 378 a 867, fundo verde claro).
  - 55 já estavam no CONTROLE. Os outros 430 foram criados (linhas 571 a 1000, abaixo da faixa amarela 570). Cinco SKUs Bling têm dois anúncios no TikTok (22786, 22596, 22359, 21625, 21622).
  - 411 no menor canal, 11 sem referência (15%), 4 subidos para 10%.
  - 19718, 19719 e 23645 (XC702 Prata, venda igual ao cheio) foram para R$ 1.279,90 (20%). 21770 foi para R$ 49,90 (Shopee acima do cheio de R$ 50).
  - 91 SKUs inativos no Bling, sem fornecedor (Shimano RC102, RC502, XC702 e RC903), usaram o custo do cadastro.
  - Promoção e Excel só com os 490 novos (PROMOÇÕES, linhas 378 a 867).
- **07/10/2026 18:44 (4ª carga, exportação com todos os ativos, 1101 SKUs):**
  - 240 SKUs novos na BASE (linhas 868 a 1107, fundo lilás). Os 5 anúncios duplicados da 3ª carga saíram do TikTok.
  - 51 já estavam no CONTROLE. Os outros 188 foram criados (linhas 1002 a 1189, abaixo da faixa amarela 1001).
  - 126 no menor canal, 44 subidos para 10%, 17 sem referência (15%). 22491 foi para R$ 31,90 (venda igual ao cheio, 20%).
  - 16859 não voltou na consulta em lote da API, mas existe no Bling: foi criado depois (linha 1189, R$ 224,90). Se um SKU não aparecer, confirme buscando só ele.
  - Fora da promoção: 12022 (margem de 7,9% até no preço cheio).
  - Promoção e Excel com 239 SKUs (PROMOÇÕES, linhas 868 a 1107).
- **07/10/2026 23:39 (5ª carga, 1125 SKUs ativos):**
  - 24 SKUs novos na BASE (linhas 1108 a 1131, fundo pêssego).
  - 12 já estavam no CONTROLE. Os outros 12 foram criados (linhas 1191 a 1202, abaixo da faixa amarela 1190).
  - 9 no menor canal, 2 sem referência (15%), 1 subido para 10% (22005, Cinta H10 Red: Shopee R$ 329,90 abaixo do custo).
  - Promoção e Excel com os 24 novos (PROMOÇÕES, linhas 1108 a 1131).
- **08/10/2026 11:00 (análise de margem e conciliação):**
  - 138 vendas (116 enviadas + 22 a enviar) nas abas ANÁLISE MARGEM VENDAS TIKTOK e CONCILIAÇÃO FINANCEIRA TIKTOK (nova).
  - Margem média real de 13,1%. 44 vendas ficaram abaixo de 10% (preço antigo antes do ajuste de 06/10, afiliados e desconto extra de R$ 5). 45 vendas conforme o CONTROLE.
  - Transferências de 07/10 (R$ 16,08) e 08/10 (R$ 691,63) bateram com a soma dos pedidos. A receber: R$ 9.975,48.
- **13/10/2026 09:29 (pedidos, comando /tiktok-pedidos):**
  - Relatório completo com 447 pedidos (26/09 a 13/10). 168 novos na ANÁLISE (linhas 140 a 307), com taxas estimadas pela regra.
  - Por engano, os 168 também foram gravados na CONCILIAÇÃO; a pedido do usuário isso foi desfeito (a conciliação voltou ao financeiro de 08/10). B31 mostra R$ 80,32: os 2 pedidos abaixo, que o financeiro ainda não registrou.
  - Margem estimada dos novos: 13,7%. 31 abaixo de 10%, todos bicicletas Nathor (R$ 197,51, R$ 207,40 e Balance a R$ 170,91).
  - Cancelado: 586481617546020579 (22808). Devolvido: 586417088865141927 (20966, reembolso de R$ 27,16). Os dois foram zerados na margem.
- **13/10/2026 11:02 (demonstrativos financeiros: income por pedido, income resumo e onhold):**
  - ANÁLISE: col. D com a situação financeira e N:R com as taxas reais nos 306 pedidos. O motivo (AD140:AD307) cita o GMV Max e o afiliado reais.
  - GMV Max em 18 pedidos (R$ 198,96) e afiliado em 13 (R$ 191,89).
  - CONCILIAÇÃO refeita: 6 transferências (R$ 1.560,50), todas iguais à soma dos pedidos. Pedido a pedido nas linhas 44 a 368, com a nova coluna S (margem real em %).
  - Diferença de R$ 50,76 explicada: devolução do 586417088865141927 (SFP de R$ 3,24 cobrado e R$ 54,00 de reembolso de logística).
- **27/10/2026 10:01 (pedidos em CSV, comando /tiktok-pedidos):**
  - Relatório completo com 882 pedidos (26/09 a 27/10). 289 linhas novas na ANÁLISE (308 a 596; 272 enviados + 17 a enviar), com taxas estimadas pela regra.
  - Margem estimada dos novos: 15,4%. 5 abaixo de 10% (3 bikes Nathor, 21303 e 23110 abaixo do CONTROLE). 21627 (Bomba Calibrador Suspensão Wild) não está no CONTROLE.
  - 17 pedidos antigos zerados: 5 cancelados e 12 devolvidos (9 do guidão 20966).
  - A ANÁLISE tem um filtro do usuário na col. F (até a linha 307): copyPaste falha ("intervalo com uma linha filtrada"). Use `repeatCell` com a fórmula da 1ª linha nova (as referências se ajustam) e com o formato. Não mexa no filtro.
- **12/11/2026 (campanha 11.11, aba nova 11.11-PROMO):**
  - 714 SKUs. Margem pelo preço da campanha: 478 OK (≥ 15%), 165 entre 10% e 15%, 35 abaixo de 10% e 35 que só caem abaixo de 10% com GMV Max. Margem média ponderada pelas vendas de 30 dias: 14,65%.
  - 615 SKUs com preço da campanha = CONTROLE − R$ 0,50. 4 acima do CONTROLE (19029, 23355, 21027, 12737). 10 SKUs Nathor repetidos com preços diferentes. Aguardando validação para criar a skill.
- **24/11/2026 13:47 (pedidos, comando /tiktok-pedidos):**
  - Relatório completo com 2.452 pedidos (26/09 a 24/11). 1.070 linhas novas na ANÁLISE (597 a 1666; 1.021 enviados + 49 a enviar), com taxas estimadas. A aba agora tem 1700 linhas.
  - Margem estimada dos novos: 14,15% (lucro R$ 17.830,51 sobre R$ 126.003,31). 200 abaixo de 10%: 66 bikes Nathor a 15% abaixo do CONTROLE (margem −2,2%), 115 vendas 5% abaixo do CONTROLE (22800 em 68) e 19 bikes a CONTROLE − R$ 0,50.
  - 40 pedidos antigos zerados: 25 cancelados (pacote perdido / falha de entrega) e 15 devolvidos.
  - Pedido de devolução **sem reembolso** (R$ 0 e 0 un. devolvidas) não é devolução: a venda continua valendo (11 casos). O script já trata isso.
  - Para gravar linhas esparsas (status, cancelados), use `update_formulas` num range único com `[]` nas linhas que não mudam: elas são puladas. Em `updateCells`, uma célula vazia `{}` apaga o valor.
- **30/11/2026 12:28 (pedidos em CSV enviado pelo usuário, comando /tiktok-pedidos):**
  - 203 pedidos novos na ANÁLISE (linhas 1704 a 1906; 60 enviados + 143 a enviar), com taxas estimadas. Margem estimada 16,85% (lucro R$ 4.437,77 sobre R$ 26.338,02).
  - 3 abaixo de 10%: bike 23620 a R$ 207,40 (CONTROLE R$ 220,00). 129 abaixo do CONTROLE, a maioria 5% (campanha). Todos os SKUs estão no CONTROLE.
  - 357 status atualizados; 15 pedidos antigos zerados (9 cancelados, 6 devolvidos). CONCILIAÇÃO não alterada.
- **01/12/2026 16:06 (pedidos + income + onhold):**
  - ANÁLISE: 63 novos (1907 a 1969), 218 status, 6 zerados. Col. D e N:R reais em 1.885 linhas (1.458 pagos, 427 a receber).
  - **Comissão da plataforma veio zerada desde meados de outubro** (ficam SFP 6%, taxa por item e GMV Max). GMV Max real: R$ 2.992,26. Margem média real 18,96%.
  - CONCILIAÇÃO: 55 transferências (R$ 146.777,42), todas batem menos 12/11 (R$ 18,87). A receber pelo onhold R$ 50.243,57. 106 ajustes (R$ 4.929,60), a maioria reembolso de logística de pacote perdido (o TikTok paga o pedido cancelado por "Pacote perdido").
  - income baixado em vários arquivos se sobrepõe: juntar sem duplicar por (demonstrativo, tipo, pedido, SKU ID). Scripts do lote em scratchpad (carga.py, cruza.py, conc.py); SKU ID → SKU Bling pelo relatório de pedidos.
- **02/12/2026 (status da campanha 11.11/12.12):**
  - Aba 11.11-PROMO renomeada para CAMPANHAS 11.11 e 12.12. Dos 714 SKUs, 637 ativos e 77 desativados (33 produtos retirados no painel). A Corrente Shimano 105 HG601 (013901) foi retirada no painel, mas ainda aparece no arquivo de ativos: conferir.
- **03/12/2026 00:00 (pedidos em CSV, comando /tiktok-pedidos):**
  - 68 pedidos novos na ANÁLISE (linhas 1970 a 2037; 47 enviados + 21 a enviar), taxas estimadas. Nenhum abaixo de 10% (menor: bikes Nathor Personagens a R$ 247,40, 10,19%). Aba ampliada para 2500 linhas.
  - 113 status atualizados; 5 zerados (3 cancelados, 2 devolvidos). As margens estimadas ainda descontam comissão pela regra, mas o TikTok está cobrando 0%: a margem real deve ficar maior.
- **07/12/2026 (pedidos em CSV até 06/12 22:58, comando /tiktok-pedidos):**
  - 197 pedidos novos na ANÁLISE (linhas 2038 a 2234; 91 enviados + 106 a enviar), taxas estimadas. Margem estimada 15,85% (lucro R$ 4.014,09 sobre R$ 25.326,09).
  - 17 abaixo de 10%: 14 bikes Nathor Aro 12 (23620, 23621, 23624) a R$ 207,40 (CONTROLE R$ 220,00) e 3 selins 22785 no preço do CONTROLE (margem 7,5% depois da alta de custo de 06/12).
  - 264 status atualizados; 9 zerados (7 cancelados, 2 devolvidos). Status gravados em blocos com range exato (um range único longo com `[]` desalinhou e foi recusado).
- **07/12/2026 (pedidos em CSV até 07/12 16:52, comando /tiktok-pedidos):**
  - 27 pedidos novos na ANÁLISE (linhas 2235 a 2261; 18 enviados + 9 a enviar), taxas estimadas. Margem estimada 15,82% (lucro R$ 430,14 sobre R$ 2.719,50).
  - 3 abaixo de 10%: 2 bikes 23620 a R$ 207,40 (CONTROLE R$ 220,00) e 1 selim 22785 a R$ 44,11 (CONTROLE R$ 49,90, 7,5%).
  - 151 status atualizados; 6 zerados (4 cancelados, 2 devolvidos). Status esparsos gravados num único `update_spreadsheet` com `repeatCell` por célula (sem risco de desalinhar).
- **09/12/2026 16:27 (pneus com imposto de 15,3%):**
  - Aba nova PNEUS CONTROLE DE ANÚNCIOS TIKTOK (177 SKUs de pneu do TikTok, em ordem de lote da PROMOÇÕES). Preço novo (col. Q) = mantém o atual se a margem com 15,3% for >= 13%; senão, o primeiro preço redondo com 13% (18729 ficou em R$ 487,90, 12,85%, por causa do preço cheio). Col. Z = versão com mínimo de 10%.
  - O usuário subiu no painel os 129 preços marcados SUBIR PREÇO (col. Q). PROMOÇÕES: C, K, L e P ("era …") nas 129 linhas. CONTROLE: L nos 128 SKUs que mudaram e col. I = L*0,153 nas 177 linhas de pneu (inclui 21293, fora do TikTok).
  - Scripts das rotinas passam a usar 15,3% nos pneus (custo_diario.py, lib.py/precos.py dos produtos novos, fórmula S do pedidos.py).
  - `update_formulas` num range longo com muitas linhas `[null]` perdeu linhas (gravou 9 preços 111 linhas acima); foi corrigido. Para linhas esparsas, use `updateCells` por bloco contíguo e confira lendo de volta.
- **09/12/2026 (campanhas e imposto universal dos pneus):**
  - CAMPANHAS 11.11 e 12.12 atualizada com prefill_template_6/7: 715 SKUs, 588 ativos e 127 pausados (82 produtos). Preço da campanha mudou só em 23557 e 013901; nova linha 720 (013901, 2º SKU ID). Vendas 30d (J) atualizadas.
  - Ativos: margem média ponderada 16,4%; nenhum pneu ativo abaixo de 10% sem GMV Max; 1 para excluir (23309); 46 abaixo de 10% só com GMV Max. Pausados que podem voltar: 36 SKUs (selins 23306, 22799, 21628; suspensão 21303; triciclos Nathor a R$ 164,40; 22808; 9088; 23110; 21 sapatilhas MX101 a 10,3%; 23407).
  - Imposto dos pneus em 15,3% também em: CONTROLE AF (margem na promoção), CAMPANHAS TIKTOK (J e M), GMV MAX (J), CAMPANHAS 11.11 e 12.12 (Q, AA, AB pela col. AI). ANÁLISE ganhou a col. AF (alíquota considerada; hoje AE); CONCILIAÇÃO soma a col. S e acompanha sozinha.
  - `updateCells` com `{}` no meio da linha apagou AH6/AH7 (já corrigido): em linhas com células puladas, grave cada célula em separado.
  - `findReplace` com `searchByRegex` e `includeFormulas` atinge linhas ocultas pelo filtro (bom para trocar fórmulas em massa); o grupo `$1` funciona, mas um padrão com `\$` não casou: prefira texto simples ou `INDEX($B:$B;ROW())`.
- **09/12/2026 (custo na data da venda e conferência de preço):**
  - ANÁLISE: custo (H) deixa de ser retroativo. Nova col. AG = custo na data da venda pelo HISTÓRICO CUSTO TIKTOK (que ganhou as 117 mudanças de 24/11). Ex.: 22785 vendido em 04/12 fica com R$ 24,00; a partir de 06/12, R$ 26,54. Vendas antes de 24/11 voltaram ao custo da época.
  - Conferência (AC, nova col. AH): 819 iguais ao painel, 913 iguais ao preço de campanha, 396 abaixo dos 2 preços (bikes Nathor 23636/23620/23634/23631, selim 22799 e 22785), 28 acima do painel. Painel e campanha são os preços de hoje: vendas antigas, feitas antes de uma mudança de preço, podem aparecer como abaixo.
  - CAMPANHAS 11.11 e 12.12: GMV Max fora da análise. Pausados que podem voltar: 46 (os 10 novos são triciclos Nathor a R$ 156,66, bikes Selim Macio 23637/23638/23639 e Balance 5440).
  - findReplace com `includeFormulas` enxerga a fórmula em pt-BR (SE, ÍNDICE, E): o padrão precisa usar esses nomes; e `MAP`/`LET` não aceitam nomes de variável que parecem célula (e2, cp2).
- **09/12/2026 (pedidos em CSV até 09/12 17:08, comando /tiktok-pedidos):**
  - 92 pedidos novos na ANÁLISE (linhas 2262 a 2353, todos a enviar), taxas estimadas, custo pela data da venda e pneus a 15,3%. Margem estimada 14,68% (lucro R$ 1.775,90 sobre R$ 12.101,07).
  - 11 abaixo de 10%: 9 bikes Nathor 23620/23621 a R$ 207,40 (9,9%), 21301 a R$ 251,00 (2,5%) e 22076 (2 un. a R$ 214,23 com o item pausado na campanha: conferência ATENÇÃO, 3,7%). 14 ABAIXO DOS 2 PREÇOS.
  - 139 status atualizados; 6 zerados (3 cancelados, 3 devolvidos). Cancelamento sem reembolso (R$ 0, 0 un.) em pedido concluído não zera a venda (o pedidos.py agora trata "Cancel" como trata "Return/Refund"). A data de cancelamento do relatório vem em MM/DD/AAAA.
- **10/12/2026 (pedidos em CSV até 10/12 16:57, comando /tiktok-pedidos):**
  - 47 pedidos novos na ANÁLISE (linhas 2354 a 2400, todos a enviar), taxas estimadas. Margem estimada 14,06% (lucro R$ 863,60 sobre R$ 6.141,12).
  - 6 abaixo de 10%: bikes Nathor Aro 12 (23620, 23624, 23623) a R$ 207,40 (9,91%). 3 com conferência ATENÇÃO (item pausado na campanha), 4 ABAIXO DOS 2 PREÇOS.
  - 83 status atualizados; 5 zerados (4 cancelados, 1 devolvido).
- **10/12/2026 (CAMPANHA IMBATÍVEL - 28/02):**
  - Arquivos prefill_template_9 (1.203 SKUs / 673 produtos) e _8 (50 recomendados). Aba nova com 100 produtos / 139 SKUs: 48 recomendados (69 SKUs), 31 que venderam 2+ un. na 11.11/12.12 (49) e 21 que venderam 1 un. (trocáveis por Shopee/ML).
  - Margem média 17,3%, menor 10,05% (22776). Fora: 462 sem estoque (Guidão X-Time Rise, Chaoyang Phantom Dry 2.30 e pares, Kenda Booster 2.40, entre outros), 66 < 10% (recomendados 16902 e 22796), 36 fora do CONTROLE.
  - Excel `Processing_result_Campaign_prefill_template_9.xlsx` entregue. 23549 (CST Camber) tem dois anúncios e entra nos dois.
  - O TikTok recusou 27 SKUs / 25 produtos (Fail_report: "somente produtos convidados podem participar"), todos acessórios baratos (varejo até R$ 79,90, menos 018785). O arquivo prefill não diz quem é convidado; todos os aceitos tinham varejo ≥ R$ 89. Saíram da aba e entraram 25 substitutos (prioridade 101 a 125: os que venderam, depois maior margem, varejo ≥ R$ 89, estoque ≥ 5). Aba com 100 produtos / 152 SKUs, margem média 19,4%. Excel completo reenviado.
  - 2º upload (lista inteira): 112 linhas voltaram como "O produto já está cadastrado na campanha" (já ativos, não é erro) e só 2 recusados por convite: 23310 e 23259 (varejo R$ 139 e R$ 399: o preço não explica sozinho quem é convidado). Trocados por 23394 e 23401 (Corrente Tanke S11 Vazada). **Nos próximos uploads, mande só os SKUs novos.** Aba: 100 produtos / 152 SKUs, margem média 19,65%.
  - O limite não é de 100 produtos (usuário). 3º upload: 458 SKUs / 303 produtos (margem ≥ 10% e estoque); 230 recusados por convite, 228 SKUs / 113 produtos aceitos e incluídos na aba (prioridade 201 a 313). Aba: 213 produtos / 380 SKUs, margem média 20,3%. 4º arquivo: 24 SKUs fora do CONTROLE com estoque (Sapatilha XC302, 21627, 22004; custo do cadastro do Bling). IDs gravados com `update_values` e apóstrofo (`'1737…`) ficam em texto.
  - Conferência final com o prefill_template_10 (campanha "Preço Imbatível", 13/07/2026 a 28/02/2027): 379 SKUs / 212 produtos ativos, todos com o mesmo preço da aba. 21627 (ativo, fora do CONTROLE) entrou na aba com custo do cadastro do Bling (R$ 71,20) e margem digitada na linha; 23394/23401 não estavam ativos e saíram. Do 4º arquivo só 21627 foi aceito.
  - `listProducts` com 100 códigos omite SKUs sem avisar (a nota diz "inativos"): reconsulte em lotes de 50 os que não voltaram.
  - Ativação manual pelo usuário (recomendados "Convidadas"): 23394, 23401 e 8 abaixo de 10% (20719, 13065, 16902, 013901, 22796, 21202, 012066, 8454; menor 7,90%). Sete foram ativados no próprio limite (col. G digitada com o preço real). Não ativados: 22785, 23562, 23560. Linhas 386 a 395, prioridade 401 a 410. Aba: 222 produtos / 389 SKUs.
  - O usuário viu que 013901 (657) e 22796 (233) tinham estoque no Bling. Causa: na consulta em lotes de 100, os SKUs que não voltaram ficaram com estoque 0. Reconsultados os 432 códigos: 92 estão inativos com estoque 0; 57 SKUs tinham estoque, mas só 5 têm margem ≥ 10% (23502, 21613, 21625, 21614, 23211); o usuário não conseguiu ativar 23502, 21613, 21625 e 21614 (não convidados); 23211 é um tamanho da Sapatilha Scott (produto 1738521961595962598), que já está na campanha com 14 SKUs. Col. AA corrigida nas linhas 390 a 395.
- **12/12/2026 (ANÁLISE × Conf. Campanha):**
  - Conferência (AG, valor copiado para AB) passou a casar o preço da venda com a aba Conf. Campanha e a dizer o nome da campanha. Nova col. AH = nome da campanha.
  - 112 ABAIXO DOS 2 PREÇOS e 5 ATENÇÃO viraram OK (ex.: Nathor 23620 a R$ 207,40 e Personagens a R$ 247,40 na Básica 11.11/Black Friday/12.12). Restam 313 ABAIXO (22799, 23636, 23634, 23631, 22785…) e 1 ATENÇÃO.
  - AB recalculada em todas as linhas com conferência; as 25 zeradas mantiveram o texto antigo. A Conf. Campanha é a foto de hoje: venda antiga no mesmo preço leva o nome da campanha atual.
- **10/12/2026 (aba DIF_CANAIS):**
  - 1.161 SKUs. Shopee comparado em 1.062 (TikTok mais caro 205, igual 587, mais barato 270); ML em 799 (mais caro 216, igual 6, mais barato 577). Sem Shopee 99, sem ML 362, sem Site 127.
  - 160 com imposto diferente, 642 margens ML estimadas, 23 com rebate, 30 marcadas CONFERIR (ex.: 013766 Shopee R$ 1.990,90; 23436; 15447/23651; 23021–23025; 15511).
- **24/11/2026 (atualização de custo do CONTROLE):**
  - Custo do fornecedor padrão no Bling (kits pela soma dos componentes) para 1.184 de 1.212 SKUs. 117 mudaram (54 subiram, 63 caíram); col. E atualizada e o custo anterior guardado em AC.
  - Sem atualização: 28 sapatilhas Shimano MX100 (só existem como excluídas no Bling) e 014055 (custo 0 no Bling).
  - 9 alertas (custo subiu e margem < 10%): pneus CST 23555, 23556, 23561, 23562, 23557, 23558; 22617; 23190; 22799.
  - SKUs com código diferente no Bling: 8560 → 08560, 16855 → 016855, 004302 → 4302, 001219 → 1219, 004459 → 4459, 014764 → 14764.
