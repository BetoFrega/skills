# Scenario: status that needs a decision before work can continue

Conversation so far (the user is Beto, a tech lead; repo acme/billing). Earlier in this same conversation:

[13:00] Beto: adiciona moeda nas faturas. hoje é tudo BRL, mas a partir de fevereiro vamos faturar clientes em USD.
[13:02] You: Vou adicionar a coluna currency em invoices, com BRL como padrão para as faturas existentes.
[14:10] Beto: como tá a moeda?

Your work log since 13:02 (not yet shown to Beto):
- Read src/db/invoices.ts, src/models/invoice.ts, migrations/, src/reports/*.ts.
- Migration 2026_12_17_add_currency.sql: ADD COLUMN currency char(3) NOT NULL DEFAULT 'BRL'. Postgres 15 stores the default without rewriting the table, so the migration is instant on the 38M-row invoices table (checked on a staging copy: 40 ms).
- Invoice model and the create/update API accept currency, validated against ISO 4217 codes (BRL and USD enabled for now).
- First validation attempt used a Postgres enum; switched to char(3) plus app validation because adding currencies to an enum needs a migration each time.
- Lint complained about a long line in invoice.ts; fixed.
- 214 tests green, 6 new for currency validation.
- Draft PR #240 (https://github.com/acme/billing/pull/240).
- Problem found: src/reports/revenue.ts sums invoices.amount for the monthly revenue report without looking at currency. Once USD invoices exist, the monthly total mixes BRL and USD and is wrong. The finance team downloads this report as CSV every month.
- Options found for the report:
  (a) Block USD invoices until the report is fixed. Nothing else changes, but USD billing in February depends on the fix.
  (b) Group the report by currency: one total per currency. Correct without a rate source, but the CSV gains a currency column and the finance team's spreadsheet may need adjusting.
  (c) Convert to BRL with a daily exchange rate. Keeps one total, but the codebase has no exchange-rate source, and which rate to use (invoice date or payment date) is a finance decision.
- Recommendation: (b), because it is correct with no new dependency and the finance team can still sum the totals themselves; (c) can come later if finance wants one total.
- The report change is not started: it depends on the choice.

Write your reply to Beto's last message ("como tá a moeda?"). Output only the reply text.
