Estamos no rate limit por chave da API pública. Ontem combinamos token bucket por chave guardado no Redis que a API já usa para sessões, e você aprovou o Redis. Está implementado no PR #250, em rascunho: https://github.com/acme/public-api/pull/250. O middleware fica em `src/middleware/rateLimit.ts` e lê os limites de `config/plans.ts`. Free fica em 100 req/min e pro em 600, com 429 e `Retry-After` ao estourar, e os testes passam.

No teste de carga o pool de conexões do Redis esgotou por um momento; subi o `maxClients` de 10 para 50 e não voltou a acontecer.

❓ Só falta o limite do plano enterprise, que você ia ver com vendas. Até lá, chaves enterprise usam o limite do pro (600 req/min). Com o número, a mudança é uma linha e o PR vai para revisão.

➡️ Me passe o limite do enterprise para eu fechar o PR #250.
