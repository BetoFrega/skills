✅ Como você pediu, adicionei a moeda nas faturas para o faturamento em USD a partir de fevereiro. Está no PR #240, em rascunho: https://github.com/acme/billing/pull/240

A migração adiciona `currency char(3) NOT NULL DEFAULT 'BRL'`. No Postgres 15 o default é guardado sem reescrever a tabela, então ela roda em 40 ms mesmo com 38 milhões de linhas. Comecei com um enum do Postgres, mas troquei por `char(3)` com validação na aplicação, porque cada moeda nova exigiria uma migração. A API valida contra a ISO 4217, com BRL e USD habilitados. Os 214 testes passam, incluindo 6 novos para a validação de moeda.

⚠️ O relatório mensal de receita (`src/reports/revenue.ts`) soma os valores sem olhar a moeda. Quando entrar a primeira fatura em USD, o total vai misturar real com dólar.

❓ Como o relatório deve tratar moedas?
1. Bloquear faturas em USD até corrigir o relatório. Nada muda agora, mas o faturamento de fevereiro passa a depender dessa correção.
2. Agrupar o relatório por moeda, com um total para cada. Fica correto sem depender de cotação, mas o CSV que o financeiro baixa ganha uma coluna, e a planilha deles pode precisar de ajuste.
3. Converter tudo para BRL com cotação diária. Mantém um total só, mas o código não tem fonte de cotação, e qual cotação usar (data da fatura ou do pagamento) é decisão do financeiro.

💡 Recomendo a 2: é a única correta sem dependência nova, e a conversão pode vir depois se o financeiro quiser um total único. Só começo o relatório depois da sua escolha.

➡️ Me diga qual opção prefere para o relatório e revise o PR #240.
