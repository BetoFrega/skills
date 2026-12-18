The invoice CSV export loaded every invoice of a customer into memory and built the whole file before sending it, which made it slow and memory-heavy for large customers. It now streams rows from a Postgres cursor straight to the response, using `pg-query-stream` (now a direct dependency).

On a staging copy, a customer with 480k invoices went from 94 s and 2.1 GB peak memory to 31 s and 140 MB. Tests pass.
