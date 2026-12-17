Sim, está resolvido no rascunho https://github.com/acme/billing/pull/212. O problema era de fuso: o teste montava a data esperada com o relógio local, e o cálculo de vencimento roda no fuso do servidor, de modo que perto da meia-noite (entre 21h e 0h no horário de Brasília) os dois discordavam do dia.

A alteração ficou restrita ao arquivo de teste, sem tocar em produção. Cem execuções seguidas, metade em horário de São Paulo e metade em UTC, terminaram todas verdes.

O teste de sessão em `tests/auth/session.test.ts` usa o mesmo padrão e talvez falhe pelo mesmo motivo; deixei como está. Corrijo também?
