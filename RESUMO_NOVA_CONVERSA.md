# Resumo para continuar em outra conversa (03/12/2026)

Leia primeiro o `CLAUDE.md` (regras, abas, colunas, histórico e pendências). Este arquivo só traz o estado atual.

## Onde está tudo
- Planilha: `1ZpeObRddsYOU6lphQaRuH2j4O_dgEzCUdV4ODTxst9w` (pt-BR, fórmulas com `;`).
- Branch de trabalho: `claude/brave-gates-3etn2o`.
- Skills: `.claude/skills/` → `tiktok-custo-diario` (madrugada), `tiktok-pedidos` (relatório de pedidos; scripts do financeiro em `scripts/financeiro/`: carga.py, cruza.py, conc.py), `tiktok-novos-produtos`, `tiktok-relatorios-navegador` (pausada).
- Relatórios reduzidos (sem dados pessoais): `.claude/skills/tiktok-relatorios-navegador/entrada/` (último: `pedidos_20261201_1606.csv`).

## Tarefas agendadas
| Tarefa | ID | Horário (Brasília) | Situação |
|---|---|---|---|
| Rotina da madrugada (custo, PROMOÇÕES, canais, novos, pedidos + e-mail) | `trig_01MYZGMJFktmjFHBDGSFZQrs` | 2h31, reforço 4h31 | Ativa. **Dispara dentro da conversa antiga** (`session_01CHBctutjeKLXwhNfZ99Lob`) |
| Abrir janela de uso às 8h (conversa nova que só responde OK) | `trig_015urtU9ZkPZMhdoKVMXEitB` | 8h00 | Ativa |
| Relatórios pelo navegador | `trig_01WuaE1TP9fMmRaQj6AuXaMH` | 10h27 / 14h57 | Pausada (o computador não fica disponível para a nuvem) |

**Na conversa nova:** peça para apontar a rotina da madrugada (`trig_01MYZGMJFktmjFHBDGSFZQrs`) para a nova conversa, ou ela continua rodando na antiga.

## Estado em 03/12
- **ANÁLISE:** 1.968 pedidos (até a linha 1969). Taxas reais (income/onhold de 01/12) em 1.885 linhas. Margem real média 18,96%. **Comissão da plataforma zerada desde meados de outubro.**
- **CONCILIAÇÃO:** refeita em 01/12. 55 transferências (R$ 146.777,42); a receber pelo onhold R$ 50.243,57; 106 ajustes (R$ 4.929,60, a maioria reembolso de pacote perdido). Pedido a pedido fica na ANÁLISE.
- **Campanha:** aba renomeada para **CAMPANHAS 11.11 e 12.12**. 637 SKUs ativos e 77 desativados (col. AF; lista dos retirados na col. AH). Conferir a Corrente Shimano 105 HG601 (013901): retirada no painel, mas ainda aparece no arquivo de ativos.
- **Última rotina da madrugada:** 02/12, OK (5 custos mudaram, 0 alertas, 152 produtos novos fora do TikTok).
- **Fluxo de pedidos:** o usuário manda o CSV `Todos_pedido-*.csv` (e, quando tiver, income/onhold); processar com `/tiktok-pedidos` e, para o financeiro, os scripts de `scripts/financeiro/`.

## Pendências principais
- 23559 (Pneu CST Czar 700x26c): custo subiu, margem −6,7% a R$ 77,90; preço mínimo p/ 10% = R$ 97,90 (decisão do usuário).
- 23450: preço do CONTROLE (R$ 879,00) acima do cheio (R$ 599,00), PROMOÇÕES não atualizada.
- Bike 23620 vendida a R$ 207,40 (preço antigo − R$ 0,50): conferir se a PROMOÇÕES com R$ 220,00 foi enviada no TikTok.
- Demais pendências: seção "Pendências" do CLAUDE.md.
- Integração direta com a API do TikTok Shop: aguardando o usuário criar a conta de desenvolvedor e o Custom App (nunca colar App Secret no chat).

## Regras que não podem ser esquecidas
- Planilha do comercial "Plano de Ação Avelar Shop" (`1EFTCnCdn6-r8DRNOW1CrPfmjxE2luqY_kma2H_uI6J8`): **só leitura**.
- Nunca alterar preço na col. L do CONTROLE, nada no Bling, nem abas de ML/Shopee.
- Relatório de pedidos não alimenta a CONCILIAÇÃO. Não copiar CPF/endereço/telefone.
- Antes de mudança grande, mostrar o plano.
