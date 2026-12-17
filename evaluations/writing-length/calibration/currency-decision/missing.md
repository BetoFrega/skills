✅ A coluna de moeda está pronta no PR #240, em rascunho: https://github.com/acme/billing/pull/240. As faturas existentes ficam em BRL, a API aceita a moeda na criação e na edição, e os testes passam. A migração é instantânea mesmo na tabela de 38 milhões de faturas.

⚠️ O relatório mensal de receita (`src/reports/revenue.ts`) soma os valores sem olhar a moeda. Quando entrar a primeira fatura em USD, o total vai misturar real com dólar. Recomendo agrupar o relatório por moeda, com um total para cada: fica correto sem depender de cotação. Posso seguir assim?
