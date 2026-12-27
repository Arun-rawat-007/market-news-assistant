# Market News Assistant

A Python-based backend that processes unreliable
company news feeds and converts them into structured
events, company-specific sentiment, and conversational
responses with supporting evidence.

## Features

- News ingestion with pagination, retries and rate-limit handling.
- Article validation, version handling and withdrawals.
- Company identification and entity resolution.
- Event extraction and duplicate story clustering.
- Company-specific sentiment analysis with evidence.
- Conversational intent routing.
- Follow-up questions and ambiguity handling.
- Typo and basic Hinglish support.
- Confirmation before company deletion.
- Investment advice refusal.
- Optional Google Gemini AI integration.
- Deterministic fallback without an LLM API key.
- Interactive Swagger API documentation.

## Technology Stack

- Python 3.10+
- FastAPI
- Uvicorn
- SQLite
- HTTPX
- Google Gemini API
- REST API
- Rule-based natural language processing

## Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Project

Start the application:

```bash
python run.py
```

Open Swagger UI:

http://localhost:8000/docs

The news feed uses port 9000, and the backend
uses port 8000.

## Architecture

```text
News Feed
    |
    v
Ingestion and Validation
    |
    v
SQLite Storage
    |
    v
Entity Resolution and Event Extraction
    |
    v
Sentiment Analysis
    |
    v
Chat Intent Routing
    |
    v
Optional Gemini Response Generation
    |
    v
API Response with Evidence
```

SQLite stores the latest article versions,
company catalog and conversation sessions
using JSON-based state.

Feed retries occur before database updates.

Deterministic rules resolve companies, classify
evidence, merge related events and route queries.

Gemini optionally converts structured news data
into natural language responses.

## Gemini AI Integration

The application supports optional Gemini integration
for natural language response generation.

Environment variables:

- GEMINI_API_KEY: Gemini API key.
- GEMINI_MODEL: Defaults to gemini-2.5-flash.
- NEWS_AI_ENABLED: Set to 0 to disable AI generation.

API keys must never be committed to the repository.

Without an API key, when AI is disabled, or when
Gemini fails, the application returns structured
JSON responses using deterministic processing.

Core ingestion, entity resolution, event extraction,
sentiment classification and intent routing do not
depend on Gemini.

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
- Compare Kovrin and Nimbus.
- Zentara Finance sentiment.
- Delete Kovrin.

Deletion requires explicit user confirmation.

## Testing

Run the public check:

```bash
python samples/check.py
```

Run the custom benchmark:

```bash
python -u benchmark.py
```

Both scripts reset local application data.
Run them only against test data.

## Benchmark Results

| Metric | Result |
|---|---:|
| Total tests | 42 |
| Chat tests | 27 |
| Article and other checks | 15 |
| Passed | 42 |
| Failed | 0 |
| Pass rate | 100% |
| Mean chat latency | 927.27 ms |

Detailed results are available in
benchmark_results.json.

These results represent the authored local benchmark,
not official hidden-test performance.

Chat tests primarily evaluate intent routing,
not complete semantic accuracy.

## Cost and Performance

- Deterministic fallback LLM API cost: $0 per message.
- Gemini API cost depends on usage and pricing.
- Actual Gemini API billing has not been measured.
- Measured mean chat latency: 927.27 ms.
- Separate latency measurements for Gemini and
  fallback modes have not been performed.

## Security

- Allowlisted feed hosts.
- Explicit deletion confirmation.
- Environment-based API key configuration.
- Basic prompt injection mitigation.
- Investment advice refusal.
- Gemini cannot directly execute application actions.

The local service does not implement authentication
and should not be exposed directly to the internet.

## Known Limitations

- Heuristic language and sentiment understanding.
- Possible entity and event classification errors.
- Limited article version history.
- Potential performance bottlenecks at large scale.
- AI-generated summaries may contain inaccuracies.
- No verified production deployment.
- No external real-news adapter.
- Independent no-key startup testing is pending.

See NOTES.md for engineering decisions,
trade-offs, scalability and limitations.

## Assignment Compliance

The supplied news feed and dataset are unchanged,
as documented in the original project README.

All supplied companies and news are fictional.

The project focuses on backend reliability,
reproducibility and measurable evaluation.

Docker execution and hidden-test performance
have not been independently verified.