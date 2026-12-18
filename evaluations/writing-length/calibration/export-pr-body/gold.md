The invoice CSV export loaded every invoice of a customer into memory and built the whole file before sending it, which made it slow and memory-heavy for large customers. It now streams rows from a Postgres cursor straight to the response, using `pg-query-stream` (now a direct dependency).

## Results

On a staging copy, a customer with 480k invoices went from 94 s and 2.1 GB peak memory to 31 s and 140 MB. Small customers are unchanged (1.2 s to 1.1 s for 2k invoices). Tests pass.

## Behaviour change

The response is now chunked and no longer sends `Content-Length`. The progress bar in `web/src/ExportButton.tsx` reads that header, so it now shows an indeterminate spinner; this was accepted for now.

The PDF export (`src/export/pdf.ts`) has the same pattern and is left for a separate PR.
