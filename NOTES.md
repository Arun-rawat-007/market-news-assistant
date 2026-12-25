# Decisions and limitations
- SQLite instead of a remote database: easy local setup; JSON state and full scans will become slow at 100,000 articles. Normalize tables, index company/date and move ingestion to a worker at scale.
- Deterministic extraction instead of LLM calls: no API cost, reproducible, but language and event clustering are heuristic. No optional LLM adapter implemented. No external news adapter.
- Allowlisted feed hosts and explicit session confirmation instead of executing arbitrary text. Deletion is logical exclusion, not physical erasure. Local demo has no authentication; do not expose publicly.
- AI error observed: earlier assistant implied background implementation was underway when it was not. No model output evaluation was performed.
- See benchmark_results.json for measured local HTTP latency and failures. Chat checks primarily test intent, not full semantic accuracy. No claim of hidden-test performance. No full article version audit history; quote extraction may omit contextual sentences. Alias-only articles and unrelated events close in time can be misclassified. No Docker verification.
