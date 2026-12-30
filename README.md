# Canary fingerprints

Canary is a model that reads companies' yearly SEC filings and ranks them by how similar they look to companies that later went bankrupt. Each set of predictions is locked, and its fingerprint is posted here, so any later change would show. When the real results come out, the predictions can be graded to check Canary's accuracy and improve future versions.

Each month its scores are locked in a file, and the fingerprint is posted here right after. Only bankruptcies after that date can show whether a score was a real prediction.

**What a fingerprint proves:** it is the SHA-256 of the whole file. If one letter of the file were changed later, the fingerprint would not match any more. So when a file is published one day, anyone can check that it is the one locked on this date.

**`fingerprints.csv`**
- `label`: everything filed in 2026 is **practice** and never counts as a prediction.
- `status_when_locked`: `clean`, `reviewed` (an unusual point in the data that had been looked at) or `needs review` (not looked at yet).
- `version`: 1 is the original, and it is the one that counts. A correction gets a new row with a higher number. Old rows are never changed.
- Each locked file also holds the fingerprint of the one before it and a random secret code, so nobody can guess the scores by trying.

**`delays.csv`** lists months that came late.

There are no company names and no scores here. Not financial advice.
