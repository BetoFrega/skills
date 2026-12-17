✅ Terminou: o PR #231, em rascunho, troca a exportação de CSV por streaming com cursor, como combinamos: https://github.com/acme/billing/pull/231

Escolhi `pg-query-stream` em vez de `DECLARE CURSOR` manual porque ele já vinha como dependência do `pg`. `exportInvoicesCsv` lê em lotes de 1000 linhas e passa pelo `csv-stringify` direto para a resposta.

Numa cópia do staging, o cliente com 480 mil faturas caiu de 94 s para 31 s, e o pico de memória de 2,1 GB para 140 MB. Os testes passam: atualizei 3 em `tests/export/csv.test.ts` e criei 1 para exportação vazia. Só medi no staging, não em produção.

⚠️ A resposta agora vai em chunks, sem `Content-Length`, e a barra de progresso de `web/src/ExportButton.tsx` depende desse header: ela vai virar um spinner sem percentual. Não mexi no frontend. Aceita o spinner ou quer que eu ajuste a barra neste PR?

💡 A exportação de PDF (`src/export/pdf.ts`) carrega tudo em memória do mesmo jeito e deve ter o mesmo problema. Não mexi nela porque estava fora do escopo; posso tratar em outro PR.

➡️ Revise o PR #231 e me diga sobre a barra de progresso.
