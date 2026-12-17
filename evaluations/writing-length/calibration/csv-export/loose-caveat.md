✅ Terminou: o PR #231, em rascunho, troca a exportação de CSV por streaming com cursor: https://github.com/acme/billing/pull/231

O cliente com 480 mil faturas caiu de 94 s para 31 s, e o pico de memória de 2,1 GB para 140 MB. Os testes passam.

⚠️ A resposta agora vai em chunks, sem `Content-Length`, e a barra de progresso de `web/src/ExportButton.tsx` depende desse header: ela vai virar um spinner sem percentual. Não mexi no frontend. Aceita o spinner ou quer que eu ajuste a barra neste PR?

💡 A exportação de PDF (`src/export/pdf.ts`) carrega tudo em memória do mesmo jeito. Não mexi nela; posso tratar em outro PR.

⚠️ As medições foram feitas só no staging; não medi em produção.
