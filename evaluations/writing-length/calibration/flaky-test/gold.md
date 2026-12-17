✅ Resolvi. O teste "computes due date" usava `new Date()`, mas o código de vencimento usa o fuso do servidor, então execuções entre 21h e 0h (UTC-3) esperavam o dia errado. A correção está no PR #212, em rascunho: https://github.com/acme/billing/pull/212

Mudei só o teste, que agora congela o relógio; nenhum código de produção mudou. Rodei o arquivo 50 vezes com `TZ=America/Sao_Paulo` e 50 com `TZ=UTC`, e as 100 passaram.

⚠️ `tests/auth/session.test.ts` também chama `new Date()` e pode ter o mesmo problema. Não mexi nele. Quer que eu corrija neste PR ou em outro?
