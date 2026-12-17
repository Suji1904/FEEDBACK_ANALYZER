# Project Feedback Analyzer

A customer-feedback analysis dashboard built with Python. The Streamlit
interface sends each review to a local FastAPI backend, which uses Google's
Gemini API to classify the feedback and identify its main theme.

## Features

- Analyze multiple reviews in one batch
- Classify each review as **positive**, **negative**, or **neutral**
- Assign a sentiment score from 1 (very negative) to 5 (very positive)
- Identify a single main theme for each review
- View average score and percentage of positive reviews
- Save analysis results in a local SQLite database
- Review all previously saved feedback in the dashboard

## Technology

- **Streamlit** - interactive web dashboard
- **FastAPI** - local analysis API
- **Google Gen AI SDK** - Gemini-based analysis
- **Pydantic** - request and response data validation
- **SQLite** - persistent local storage
- **uv** - Python environment and dependency management

## Project Structure

```text
PROJECT_FEEDBACK_ANALYZER/
├── api.py                        # FastAPI backend and Gemini integration
├── app.py                        # Streamlit dashboard
├── database.py                   # SQLite initialization and storage
├── feedback.db                   # Local feedback database
├── sample_reviews.txt            # Example customer reviews
├── pyproject.toml                # Project metadata and dependencies
└── src/project_feedback_analyzer/
    └── __init__.py               # Package entry point
```

## Prerequisites

- Python 3.13 or later
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- A Google Gemini API key

## Setup

Clone or open the project directory, then install the dependencies:

```powershell
cd C:\Python-for-AI\PROJECT_FEEDBACK_ANALYZER
uv sync
```

Create a `.env` file in the project root and add your API key:

```dotenv
GOOGLE_API_KEY=your_api_key_here
```

Alternatively, set the key as a terminal environment variable:

```powershell
$env:GOOGLE_API_KEY="your_api_key_here"
```

Keep the API key private and do not commit `.env` or other secret files.

## Running the Application

The dashboard requires the FastAPI backend and the Streamlit app to run
at the same time.

### 1. Start the API

In the first terminal:

```powershell
cd C:\Python-for-AI\PROJECT_FEEDBACK_ANALYZER
uv run uvicorn api:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation
is available at `http://127.0.0.1:8000/docs`.

### 2. Start the dashboard

In a second terminal:

```powershell
cd C:\Python-for-AI\PROJECT_FEEDBACK_ANALYZER
uv run streamlit run app.py
```

Open the local Streamlit URL shown in the terminal, typically
`http://localhost:8501`.

## Using the Dashboard

1. Enter one customer review per line in the text box.
2. Click **Analyze**.
3. Review the labels, scores, and themes in the results table.
4. View the summary metrics and most common theme.
5. Click **Save to database** to store the current results.
6. Expand **Saved history** to view all previously stored reviews.

You can also use `sample_reviews.txt` as a source of example feedback.

## API Usage

Send a review to the backend:

```powershell
Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:8000/analyze" `
  -ContentType "application/json" `
  -Body '{"text":"The delivery was fast and the product quality is excellent."}'
```

Example response:

```json
{
  "label": "positive",
  "score": 5,
  "theme": "delivery"
}
```

## Database

The application stores saved results in `feedback.db` using SQLite. The database
table contains:

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | Primary key |
| `review` | TEXT | Original customer review |
| `label` | TEXT | Positive, negative, or neutral |
| `score` | INTEGER | Score from 1 to 5 |
| `theme` | TEXT | Main topic identified by the model |

The table is created automatically the first time the dashboard starts.