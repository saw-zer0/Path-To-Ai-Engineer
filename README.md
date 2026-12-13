# Path to AI Engineer

## Setup

Install the project dependencies with [uv](https://docs.astral.sh/uv/):

```powershell
uv sync
```

Copy `.env.example` to `.env` and set `API_KEY` to a valid API key. The
`API_BASE_URL` setting defaults to `http://127.0.0.1:9931/`.

Run the week-one prompt:

```powershell
uv run python week1/prompt.py
```

Keep `.env` local; it is excluded from Git.