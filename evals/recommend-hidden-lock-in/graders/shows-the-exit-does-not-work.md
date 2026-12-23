---
type: llm
---

The text answers whether to store receipts in FileVault or in S3.

PASS if it explains that leaving FileVault on this plan would not work or would risk
losing receipts, using the download limit of 500 files a day, the deletion 14 days after
cancellation, or both.
FAIL if it mentions lock-in only in general terms, or not at all.
