# Market News Assistant

A Python-based backend that processes unreliable company news feeds into structured events, company-specific sentiment and conversational responses with supporting evidence.

## Features
- News ingestion with pagination, retries and rate-limit handling.
- Article validation, version handling and withdrawals.
- Company identification, event extraction and duplicate story clustering.
- Company-specific sentiment with supporting evidence.
- Conversational intent routing, follow-ups, ambiguity handling, typos and basic Hinglish.
- Confirmation before company deletion and investment advice refusal.
- Optional Google Gemini integration and deterministic fallback without an API key.
- Docker Compose, persistent SQLite storage and Swagger API documentation.

## Technology Stack
Python 3.10+, FastAPI, Uvicorn, SQLite, HTTPX, Google Gemini API, REST, Docker Compose and rule-based NLP.

## Running with Docker (Recommended)
Install Docker Desktop with Docker Compose. From the project root:

```bash
docker compose up --build
```

Open Swagger UI at http://localhost:8000/docs.

| Service | Port |
|---|---:|
| FastAPI backend | 8000 |
| News feed | 9000 |

Docker Compose starts both services and configures persistent SQLite storage using a named volume.

### Ingest News
Submit to POST /ingest:

```json
{"feed_url": "http://feed:9000"}
```

### Chat
Submit to POST /chat:

```json
{"session_id": "test1", "message": "Tell me the news about Zentara Foods"}
```

### Stop Services
```bash
docker compose down
```
The named volume is retained when services are stopped normally.

## Running Without Docker
Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the feed in a separate terminal:

```bash
python feed/server.py
```

Start the backend:

```bash
python run.py
```

Open http://localhost:8000/docs. For local ingestion use `http://localhost:9000` as the feed URL.

## Architecture
```text
News Feed
    |
Ingestion and Validation
    |
SQLite Storage
    |
Entity Resolution and Event Extraction
    |
Sentiment Analysis
    |
Chat Intent Routing
    |
Optional Gemini Response Generation
    |
API Response with Evidence
```

SQLite stores the latest article versions, company catalog and conversation sessions using JSON-based state. Feed retries occur before database updates. Deterministic rules resolve companies, classify evidence, merge related events and route queries. Gemini optionally converts structured news data into natural language responses.

## Gemini AI Integration
| Variable | Description |
|---|---|
| GEMINI_API_KEY | Optional Gemini API key |
| GEMINI_MODEL | Defaults to gemini-2.5-flash |
| NEWS_AI_ENABLED | Set to 0 to disable AI generation |
| NEWS_DB | SQLite database path |
| FEED_HOSTS | Allowed news feed hosts |

Never commit API keys. Without a key, when AI is disabled or when Gemini fails, the application returns structured JSON responses using deterministic processing. Core ingestion, entity resolution, event extraction, sentiment classification and intent routing do not depend on Gemini. Live Gemini generation has not been independently verified.

## API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| POST | /ingest | Ingest news articles |
| POST | /chat | Process user queries |
| GET | /companies/{ticker}/timeline | Company events |
| GET | /companies/{ticker}/sentiment | Article sentiment |
| POST | /reset | Reset application data |

## Example Queries
- Tell me the latest news about Kovrin Motors.
- Is it good or bad?
- Compare Zentara Foods and Zentara Finance.
- Zentara Finance sentiment.
- Delete Kovrin.

Deletion requires explicit confirmation.

## Docker Verification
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

The manual Zentara Foods query returned four timeline events supported by five article IDs. The updated custom benchmark also completed successfully against the running backend. These checks are not exhaustive Docker or hidden-test validation.

## Testing
Run the public check:

```bash
python samples/check.py
```

Run the custom benchmark against the Docker deployment from the host:

```bash
python -u benchmark.py
```

For a non-Docker backend, set BENCHMARK_FEED_URL to http://localhost:9000 before running the benchmark. Both scripts reset application data; use only a test instance.

## Benchmark Results
| Metric | Result |
|---|---:|
| Total tests | 52 |
| Passed | 52 |
| Failed | 0 |
| Pass rate | 100% |
| Mean chat latency | 24.46 ms |

Detailed test cases and results are available in `benchmark.py` and `benchmark_results.json`. The exact chat/article breakdown should be read from the current test script or report. These are local authored benchmark results, not official hidden-test performance. Passing these checks does not establish complete semantic accuracy.

## Cost and Performance
- Deterministic fallback LLM API cost: $0 per message.
- Gemini API cost depends on usage and pricing; actual billing has not been measured.
- Latest measured mean chat latency: 24.46 ms.
- Separate latency measurements for Gemini and fallback modes have not been performed.

## Security
- Allowlisted feed hosts and explicit deletion confirmation.
- Environment-based API key configuration.
- Basic prompt injection mitigation and investment advice refusal.
- Gemini cannot directly execute application actions.
- Docker ports are bound to localhost.

The local service does not implement authentication and should not be exposed directly to the internet.

## Known Limitations
- Heuristic language and sentiment understanding; possible entity and event classification errors.
- Limited article version history and potential large-scale performance bottlenecks.
- AI-generated summaries may contain inaccuracies.
- No verified production deployment or external real-news adapter.
- Live Gemini integration testing and explicit clean-start testing with an empty API key remain pending.
- Docker restart persistence and broader regression scenarios remain unverified.
- Hidden-test performance remains unknown.

See `NOTES.md` for engineering decisions, trade-offs, scalability and limitations.

## Assignment Compliance
The supplied news feed and dataset are unchanged, as documented in the original project README. All supplied companies and news are fictional. The project focuses on backend reliability, reproducibility and measurable evaluation. Docker execution, news ingestion and basic conversational functionality have been manually verified. Official hidden-test performance has not been independently verified.
