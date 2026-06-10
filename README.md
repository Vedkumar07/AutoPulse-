Automobile Market Analytics Dashboard

Project Overview
- Name: Automobile Market Analytics Dashboard — end-to-end ETL + analysis + Power BI demo.
- Description: Python pipeline that collects vehicle makes/models from the NHTSA API, stores them in SQLite, cleans and aggregates with Pandas, and produces artifacts for Power BI visualization.

Quick Start
1. Clone the repo and enter the project folder:

```bash
git clone <your-repo-url>
cd Python_proj
```

2. Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt
```

Run the ETL
- From the repository root run:

```bash
python -m automarket.src.etl
```

- Output files are written to `automarket/output` (clean CSV, aggregation CSV, plots, and a saved toy pipeline).

Analysis
- Run the analysis script for EDA and a toy ML pipeline:

```bash
python notebooks\analysis.py
```

Power BI
- Follow `automarket/docs/power_bi_walkthrough.md` to import `automarket/output/vehicles_cleaned.csv` and build visuals.
- Placeholder screenshots are in `automarket/docs/screenshots/`.

Docker & CI
- Docker: build and run the ETL inside a container:

```powershell
docker build -t automarket:latest .
docker run --rm automarket:latest
```

- CI: a GitHub Actions workflow at `.github/workflows/etl.yml` runs the ETL on push/schedule and uploads `automarket/output` as an artifact.

Testing
- Run tests with:

```bash
python -m pytest -q
```

Resume / Interview Pitch
- Resume bullet: "Built an end-to-end data pipeline that ingested vehicle data from public APIs, stored it in SQL, cleaned and analyzed it with Python/Pandas, and delivered a Power BI dashboard to visualize market trends."
- Pitch: "I built a modular ETL that collects vehicle data, persists it in SQL, performs cleaning and aggregation with Pandas, and feeds a Power BI dashboard; it's production-ready (Docker + CI) and easy to extend to other sources (CarDekho/Cars24/Kaggle)."

Next steps (optional)
- Replace SQLite with Postgres/MySQL and add migrations.
- Add additional collectors (CarDekho, Cars24, Kaggle) and incremental updates.
- Create an actual `.pbix` file and publish to Power BI Service with scheduled refresh.

Files of interest
- `automarket/src` — ETL, collectors, DB helpers
- `automarket/src/db/schema.sql` — database schema
- `notebooks/analysis.py` — EDA and toy ML pipeline
- `automarket/docs/power_bi_walkthrough.md` — Power BI walkthrough

If you want, I can add a short `presentation.md` with interview talking points and screenshots, or push this repo to GitHub for you if you provide the remote URL.
