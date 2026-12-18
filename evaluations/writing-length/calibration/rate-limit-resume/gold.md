Estamos no rate limit por chave da API pública. Está implementado no PR #250, em rascunho: https://github.com/acme/public-api/pull/250. Free fica em 100 req/min e pro em 600, com 429 e `Retry-After` ao estourar, e os testes passam.

❓ Só falta o limite do plano enterprise, que você ia ver com vendas. Até lá, chaves enterprise usam o limite do pro (600 req/min). Com o número, a mudança é uma linha e o PR vai para revisão.
