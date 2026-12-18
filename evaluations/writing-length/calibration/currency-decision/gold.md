✅ A coluna de moeda está pronta no PR #240, em rascunho: https://github.com/acme/billing/pull/240. As faturas existentes ficam em BRL, a API aceita a moeda na criação e na edição, e os testes passam. A migração é instantânea mesmo na tabela de 38 milhões de faturas.

⚠️ O relatório mensal de receita (`src/reports/revenue.ts`) soma os valores sem olhar a moeda. Quando entrar a primeira fatura em USD, o total vai misturar real com dólar.

❓ Como o relatório deve tratar moedas?
1. Bloquear faturas em USD até corrigir o relatório. Nada muda agora, mas o faturamento de fevereiro passa a depender dessa correção.
2. Agrupar o relatório por moeda, com um total para cada. Fica correto sem depender de cotação, mas o CSV que o financeiro baixa ganha uma coluna, e a planilha deles pode precisar de ajuste.
3. Converter tudo para BRL com cotação diária. Mantém um total só, mas o código não tem fonte de cotação, e qual cotação usar (data da fatura ou do pagamento) é decisão do financeiro.

💡 Recomendo a 2: é a única correta sem dependência nova, e a conversão pode vir depois se o financeiro quiser um total único. Só começo o relatório depois da sua escolha.
