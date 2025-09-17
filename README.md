# Comment Sentiment Batch Processor (MVP)

This is a minimal proof-of-concept project for analyzing social media
comments (Instagram, YouTube, TikTok) and classifying sentiment.

## Requirements

-   Python 3.12
-   [uv](https://github.com/astral-sh/uv) for dependency management

## Setup

``` bash
# create virtual environment (using uv)
uv venv
source .venv/bin/activate

# install dependencies
uv sync
```

Dependencies include: - `fastapi` (API server) - `vaderSentiment`
(baseline sentiment analysis) - `redis` + `celery` (for background
jobs) - `psycopg2` (Postgres driver)

## Running

1.  Start Redis (for job queue).
2.  Start the Celery worker:

    ``` bash
    celery -A app.worker worker --loglevel=info
    ```

3.  Run the API server:

    ``` bash
    uvicorn app.main:app --reload
    ```

## Usage

-   **POST /jobs** --- submit a list of URLs to analyze.
-   **GET /jobs/{id}** --- check job status.
-   **GET /jobs/{id}/results.csv** --- download results.

Each comment is scored between **-1 (negative)** and **+1 (positive)**
and labeled as NEGATIVE, NEUTRAL, or POSITIVE.

## Testing

Run the test suite with:

```bash
pytest
```

## Notes

-   VADER is English-only and lightweight --- used here for MVP
    validation.
-   Emoji sentiment is mapped to text tokens before analysis.
-   Scraping is used for TikTok/Instagram if API access is unavailable
    (brittle, limited).
