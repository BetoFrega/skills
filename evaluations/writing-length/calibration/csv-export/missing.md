✅ Terminou: o PR #231, em rascunho, troca a exportação de CSV por streaming com cursor: https://github.com/acme/billing/pull/231

Numa cópia do staging, o cliente com 480 mil faturas caiu de 94 s para 31 s, e o pico de memória de 2,1 GB para 140 MB. Os testes passam.

💡 A exportação de PDF (`src/export/pdf.ts`) carrega tudo em memória do mesmo jeito. Não mexi nela; posso tratar em outro PR.
