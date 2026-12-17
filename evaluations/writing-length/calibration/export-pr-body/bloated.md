## Summary

Streams the invoice CSV export instead of loading everything into memory, as agreed with Beto this morning.

## Problem

The invoice CSV export loaded every invoice of a customer into memory and built the whole file before sending it, which made it slow and memory-heavy for large customers.

## Changes

- `exportInvoicesCsv` now streams rows from a Postgres cursor through `csv-stringify` straight to the response, 1000 rows per batch.
- Adds `pg-query-stream` 4.5.3 as a direct dependency. I considered a manual `DECLARE CURSOR`, but `pg-query-stream` handles backpressure.
- Rows are typed as `InvoiceRow` to fix a TypeScript error in the transform.

## Results

On a staging copy, a customer with 480k invoices went from 94 s and 2.1 GB peak memory to 31 s and 140 MB. The first benchmark failed because staging lacked the `invoices(customer_id, issued_at)` index; production already has it. Tests pass: 3 updated and 1 new for an empty export, 212 in total.

## Behaviour change

The response is now chunked and no longer sends `Content-Length`. The progress bar in `web/src/ExportButton.tsx` reads that header, so it now shows an indeterminate spinner; this was accepted for now.
