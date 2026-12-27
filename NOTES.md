# Engineering Decisions and Limitations

## 1. Architecture and Technical Decisions

### Decision 1: SQLite for Storage

- Selected SQLite for simple local setup and persistence.
- Rejected PostgreSQL to avoid additional infrastructure.
- Application state is stored as JSON inside SQLite.
- Normalized tables and indexes would improve scalability.

### Decision 2: Hybrid Rule-Based and AI Processing

- Selected deterministic rules for entity resolution,
  event extraction, sentiment analysis and intent routing.
- Integrated Google Gemini for optional natural language
  response generation.
- Rejected mandatory LLM processing to reduce dependency,
  cost, latency and unpredictable behavior.
- Deterministic fallback keeps the application functional
  without an external API key.

### Decision 3: Controlled and Safe Operations

- Used allowlisted feed hosts and explicit session-based
  confirmation before company deletion.
- Rejected unrestricted execution of user instructions.
- Deletion uses logical exclusion rather than
  physical removal.
- Gemini generates responses but does not directly
  execute application actions.

## 2. LLM Usage

Gemini is called when:

- GEMINI_API_KEY is available.
- NEWS_AI_ENABLED is set to 1.
- Relevant structured news data is available.
- The request reaches the news response generation stage.

Gemini is not used for:

- Feed ingestion and validation.
- Company identification.
- Event extraction and clustering.
- Sentiment classification.
- Intent routing.
- Deletion confirmation and execution.
- Investment advice refusal.

The default model is gemini-2.5-flash.

If the API key is missing, AI is disabled, or Gemini
fails, the application returns deterministic JSON
responses.

Gemini mode improves response readability, while
deterministic mode prioritizes reproducibility.

Comparative accuracy and scoring of both modes
have not been independently measured.

## 3. Benchmark Results

| Metric | Result |
|---|---:|
| Total tests | 42 |
| Chat tests | 27 |
| Article and other tests | 15 |
| Passed | 42 |
| Failed | 0 |
| Pass rate | 100% |
| Mean chat latency | 927.27 ms |

Results are available in benchmark_results.json.

These are local benchmark results, not official
hidden-test results.

Chat tests primarily measure intent accuracy rather
than complete semantic correctness.

## 4. Cost and Latency

- Deterministic fallback LLM API cost: $0 per message.
- Gemini API cost depends on token usage and pricing.
- Actual Gemini API billing has not been measured.
- Measured mean chat latency: 927.27 ms.
- Separate latency measurements for Gemini and
  fallback modes have not been performed.

## 5. AI-Assisted Development

AI assistance was used during development and debugging.

One incorrect AI suggestion was to execute run_tests.py
instead of the project's benchmark.py script.

The correct benchmark script was subsequently used,
with live progress logging and request timeouts.

AI-generated suggestions require verification against
the actual project implementation.

## 6. Scaling to 100,000 Articles

Potential bottlenecks:

- Full scans of stored article records.
- JSON serialization and deserialization.
- Repeated event extraction and clustering.
- Synchronous ingestion.
- Database locking during data processing.
- Increasing LLM context size.

Proposed improvements:

- Normalize database tables.
- Index company identifiers and publication dates.
- Introduce background ingestion workers.
- Process article updates incrementally.
- Cache extracted events and sentiment.
- Add pagination and bounded LLM context.
- Consider PostgreSQL for concurrent workloads.

## 7. Known Limitations

- Rule-based language understanding is heuristic.
- Ambiguous company references may be misclassified.
- Alias-only articles may be missed.
- Related events may be incorrectly grouped.
- Evidence extraction may omit surrounding context.
- No complete article version audit history.
- Prompt injection mitigation is not exhaustive.
- AI-generated summaries may contain inaccuracies.
- No authentication for public deployment.
- No external real-news adapter.
- Docker execution has not been verified.
- Independent no-key startup verification is pending.
- Hidden-test performance remains unknown.

## 8. Future Improvements

- Improved multilingual understanding.
- More robust event clustering.
- Independent semantic accuracy evaluation.
- Separate Gemini and fallback benchmarks.
- Token usage and cost monitoring.
- Authentication and API rate limiting.
- Production-ready deployment.