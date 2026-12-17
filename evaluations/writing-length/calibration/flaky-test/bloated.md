✅ Resolvi. O teste "computes due date" usava `new Date()`, mas o código de vencimento usa o fuso do servidor, então execuções entre 21h e 0h (UTC-3) esperavam o dia errado. Por isso a falha era intermitente. A correção está no PR #212, em rascunho: https://github.com/acme/billing/pull/212

Mudei só o teste, que agora congela o relógio em 2026-12-10T23:30:00-03:00 com `vi.useFakeTimers` e `vi.setSystemTime`. Nenhum código de produção mudou, só o arquivo de teste. Rodei o arquivo 50 vezes com `TZ=America/Sao_Paulo` e 50 com `TZ=UTC`, e as 100 passaram. A suíte completa passou uma vez, o que é pouca amostra, então a confirmação final vem das próximas execuções do CI.

⚠️ `tests/auth/session.test.ts` também chama `new Date()` e pode ter o mesmo problema. Não mexi nele nem confirmei que falha. Quer que eu corrija neste PR ou em outro?

➡️ Revise o PR #212 e me diga se quer a correção no teste de sessão.
