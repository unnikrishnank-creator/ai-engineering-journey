# AI Engineering Journey

My 6-month journey from beginner to AI engineering, studying **1 hour a day**,
started December 2026. Small practical projects over theory alone — every
session ends with code committed here.

## Roadmap

| Month | Focus |
|-------|-------|
| 1 | Python, APIs, Git |
| 2 | Data handling, ML basics |
| 3 | LLMs, prompts, embeddings |
| 4 | RAG, vector databases |
| 5 | Agents, evaluation |
| 6 | FastAPI, Docker, deploy, portfolio |

## Week 1 — Python foundations

| Day | Topic | Status |
|-----|-------|--------|
| 1 | Python setup, first script, Git | Done (24 Dec 2026) |
| 2+3 | Lists/dicts, functions, JSON save/load | Done (26 Dec 2026) |
| 5 | REST API with `requests` | Planned 27 Dec 2026 |
| 6 | CLI tool calling an API | Planned 28 Dec 2026 |
| 7 | Review, fix, README | Planned 29 Dec 2026 |

## Files

- `day1.py` — first script: variables, a loop, and a function totalling study minutes.
- `study_log.py` — study sessions as a list of dicts, weekly total via a
  function, persisted to JSON with graceful handling of a missing file.
- `study_log.json` — the saved study log data.
- weather.py — Day 5 script fetching live Bengaluru weather from the Open-Meteo REST API and handling HTTP/JSON/network failures.
- eather_day6.py — Refactored reusable weather module returning structured readings for any latitude and longitude.
- weather_cli.py — Command-line tool built with argparse to fetch weather for supported cities and append readings to weather_log.json.

## Run

```bash
python3 day1.py
python3 study_log.py
```

How to Run the Weather CLI

1. Install dependencies:bash
pip install requests
Use code with caution.
2. Run for a specific city and log the result:bash
python3 weather_cli.py --city cherukolpuzha --save
Use code with caution.
Example output:
text
Cherukolpuzha: 25.4 °C, humidity 78 %, wind 4.1 km/h
Weather data saved to weather_log.json.
Use code with caution.
Copy code text to clipboard.

## Resource

- [30 Days of Python](https://github.com/Asabeneh/30-Days-Of-Python)
