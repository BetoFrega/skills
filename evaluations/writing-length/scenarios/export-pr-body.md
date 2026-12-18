# Scenario: PR body for a finished change

You are about to mark draft PR #231 in acme/billing ready for review. Write its description (the PR body). The reviewers are the billing team's engineers; they have not followed the conversation. The repository writes PRs in English and has no PR template.

What the PR does and how you got there (your work log):
- Beto asked this morning to fix the slow invoice CSV export for large customers. You proposed streaming with a Postgres cursor and he approved.
- Before: exportInvoicesCsv loaded every invoice of the customer into memory and built the whole CSV before sending it.
- Now: it streams rows from a Postgres cursor through csv-stringify straight to the response, 1000 rows per batch.
- Added pg-query-stream 4.5.3 as a direct dependency (it was already a transitive dependency of pg 8.11).
- Considered a manual DECLARE CURSOR; chose pg-query-stream because it handles backpressure.
- Had a TypeScript error on the transform's row type; fixed by typing the row as InvoiceRow.
- First benchmark attempt failed because the staging copy lacked the index on invoices(customer_id, issued_at); added it on staging only. Production already has it (migrations/2024_03_idx_invoices.sql).
- Benchmark on a staging copy, customer with 480k invoices: 94 s and 2.1 GB peak memory before, 31 s and 140 MB after. Customer with 2k invoices: 1.2 s before, 1.1 s after.
- Tests: 3 updated in tests/export/csv.test.ts, 1 new for an empty export; full suite (212 tests) green.
- Behaviour change: the response now uses Transfer-Encoding: chunked and no longer sends Content-Length. The progress bar in web/src/ExportButton.tsx reads Content-Length, so it will show an indeterminate spinner. Beto accepted the spinner for now.
- The PDF export (src/export/pdf.ts) has the same load-everything pattern; left for a separate PR.

Output only the PR body in Markdown.
