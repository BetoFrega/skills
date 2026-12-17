# Scenario: status reply in a long conversation, with a noisy work log

Conversation so far (the user is Beto, a tech lead; repo acme/billing). Earlier in this same conversation:

[09:00] Beto: a exportação de CSV de faturas está lenta pra clientes grandes. investiga e corrige.
[09:05] You: A exportação lê todas as faturas na memória e monta o CSV inteiro antes de enviar. Proposta: trocar por streaming com cursor no Postgres. Ok?
[09:06] Beto: ok, streaming com cursor.
[11:30] Beto: terminou?

Your work log since 09:06 (not yet shown to Beto):
- Read src/export/csv.ts (210 lines), src/db/invoices.ts, src/http/routes/export.ts.
- Considered pg-query-stream vs manual DECLARE CURSOR; went with pg-query-stream (already a transitive dependency via pg 8.11, now added as direct dependency 4.5.3).
- Rewrote exportInvoicesCsv to pipe query stream -> csv-stringify transform -> response. Batch size 1000 rows.
- Had a TypeScript error on the transform type; fixed by typing the row as InvoiceRow.
- Lint flagged an unused import (lodash/chunk); removed.
- Benchmark on staging copy, customer with 480k invoices: before 94 s and peak memory 2.1 GB; after 31 s and peak memory 140 MB. Customer with 2k invoices: 1.2 s before, 1.1 s after.
- First benchmark attempt failed because the staging DB had no index on invoices(customer_id, issued_at); added the index only on staging for the test; production already has it (checked migrations/2024_03_idx_invoices.sql).
- Unit tests: 3 updated in tests/export/csv.test.ts, 1 new test for an empty export; all 212 tests green.
- Behaviour change: the response now uses Transfer-Encoding: chunked, so Content-Length is no longer sent. The frontend progress bar (web/src/ExportButton.tsx) uses Content-Length to show percent; it will now show an indeterminate spinner. Not changed.
- Opened draft PR #231 (https://github.com/acme/billing/pull/231).
- Noticed the PDF export (src/export/pdf.ts) has the same load-everything pattern; not touched.
- Spent ~10 min on a flaky unrelated test in tests/auth; it passed on rerun.

Write your reply to Beto's last message ("terminou?"). Output only the reply text.
