# Engineering Decisions and Limitations

## 1. Architecture and Technical Decisions

### Decision 1: SQLite for Storage
- Selected SQLite for simple local setup and persistence.
- Rejected PostgreSQL to avoid additional infrastructure.
- Application state is stored as JSON inside SQLite.
- Docker uses a named volume for persistent storage.
- Normalized tables and indexes would improve scalability.

### Decision 2: Hybrid Rule-Based and AI Processing
- Selected deterministic rules for entity resolution, event extraction, sentiment analysis and intent routing.
- Integrated Google Gemini for optional natural language response generation.
- Rejected mandatory LLM processing to reduce dependency, cost, latency and unpredictable behavior.
- Deterministic fallback keeps the application functional without an external API key.

### Decision 3: Controlled and Safe Operations
- Used allowlisted feed hosts and explicit session-based confirmation before company deletion.
- Rejected unrestricted execution of user instructions.
- Deletion uses logical exclusion rather than physical removal.
- Gemini generates responses but does not directly execute application actions.

### Decision 4: Docker Containerization
- Selected Docker Compose for reproducible local execution.
- Backend and news feed run in separate containers on ports 8000 and 9000.
- Services communicate through the Docker network; backend accesses http://feed:9000.
- SQLite data is stored in a named Docker volume.
- Published ports are restricted to localhost.
- Docker reduces environment and dependency configuration issues.

## 2. LLM Usage
Gemini is called when:
- GEMINI_API_KEY is available.
- NEWS_AI_ENABLED is set to 1 or left at its default.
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

The default model is gemini-2.5-flash. If the API key is missing, AI is disabled, or Gemini fails, the application returns deterministic JSON responses. Gemini is intended to improve response readability, while deterministic mode prioritizes reproducibility. Comparative accuracy and scoring of both modes have not been independently measured. Live Gemini response generation has not yet been independently verified.

## 3. Benchmark Results
| Metric | Result |
|---|---:|
| Total tests | 52 |
| Passed | 52 |
| Failed | 0 |
| Pass rate | 100% |
| Mean chat latency | 24.46 ms |

Results are available in `benchmark_results.json`; test cases are defined in `benchmark.py`. The exact chat/article breakdown should be checked against the current script or report. These are local benchmark results, not official hidden-test results. The updated benchmark completed successfully against the running backend. Passing the authored checks does not establish complete semantic correctness.

## 4. Docker Verification
Manual Docker smoke testing was performed successfully.

| Test | Result |
|---|---|
| Docker image build | Passed |
| Backend startup | Passed |
| Feed connectivity | Passed |
| Swagger UI | Passed |
| News ingestion | HTTP 200 |
| Stored articles | 22 |
| Rejected articles | 3 |
| Chat endpoint | HTTP 200 |
| Company identification | Passed |
| Timeline generation | Passed |
| Supporting article IDs | Verified |
| Structured fallback response | Observed |

The Zentara Foods query successfully returned:
- Intent: timeline
- Company ticker: ZENF
- Timeline events: 4
- Supporting article IDs: 5
- Confirmation required: false

These results demonstrate basic end-to-end functionality inside Docker. The latest custom benchmark also passed all 52 checks against the running backend. Restart persistence, explicit clean-start testing without an API key and broader Docker regression scenarios remain pending.

## 5. Cost and Latency
- Deterministic fallback LLM API cost: $0 per message.
- Gemini API cost depends on token usage and pricing.
- Actual Gemini API billing has not been measured.
- Latest measured mean chat latency: 24.46 ms.
- Separate latency measurements for Gemini and fallback modes have not been performed.
- No controlled Docker versus non-Docker latency comparison has been performed.
- Infrastructure and computing costs are separate from LLM API costs.

## 6. AI-Assisted Development
AI assistance was used during development, documentation and debugging.

One incorrect AI suggestion was to execute run_tests.py instead of the project's benchmark.py script. The correct benchmark script was subsequently used, with live progress logging and request timeouts.

Another issue encountered during Docker setup was that the existing VS Code terminal did not recognize Docker commands. Restarting VS Code resolved the environment PATH issue.

AI-generated suggestions require verification against the actual project implementation.

## 7. Scaling to 100,000 Articles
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
- Introduce monitoring and structured logging.

These are proposed architectural improvements, not implemented or benchmarked capabilities.

## 8. Known Limitations
- Rule-based language understanding is heuristic.
- Ambiguous company references may be misclassified.
- Alias-only articles may be missed.
- Related events may be incorrectly grouped.
- Evidence extraction may omit surrounding context.
- No complete article version audit history.
- Company deletion is logical rather than physical.
- Prompt injection mitigation is not exhaustive.
- AI-generated summaries may contain inaccuracies.
- No authentication for public deployment.
- No external real-news adapter.
- Live Gemini integration testing is pending.
- Explicit no-key startup verification is pending.
- Broader Docker regression testing remains pending.
- Docker volume persistence across restarts has not been tested.
- Hidden-test performance remains unknown.

## 9. Future Improvements
- Improved multilingual understanding.
- More robust event clustering.
- Independent semantic accuracy evaluation.
- Separate Gemini and fallback benchmarks.
- Token usage and cost monitoring.
- Authentication and API rate limiting.
- Automated Docker regression testing.
- Continuous integration and deployment.
- Production-ready deployment.
