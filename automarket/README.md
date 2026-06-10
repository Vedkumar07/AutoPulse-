Automobile Market Analytics Dashboard

Overview
- Small starter ETL that pulls vehicle makes/models from the public NHTSA API, stores them in SQLite, and produces a cleaned CSV ready for analysis / Power BI.

Quick start
1. Create a virtualenv and install deps:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the ETL (writes `output/vehicles_cleaned.csv`):

```bash
# from the repository root run as a module so package imports resolve
python -m automarket.src.etl
```

Docker
------
Build and run the ETL in Docker:

```powershell
docker build -t automarket:latest .
docker run --rm automarket:latest
```

CI
--
A GitHub Actions workflow is included at `.github/workflows/etl.yml` which installs dependencies and runs the ETL daily. The workflow uploads `automarket/output` as an artifact.

Notes
- This demo uses SQLite for local development; swap to MySQL/Postgres by updating `src/db/db.py`.
- Use Power BI to connect to `output/vehicles_cleaned.csv` or the database.

Interview pitch
"I built a small data pipeline that collected vehicle makes and models from the NHTSA public API, stored the data in SQL, cleaned and aggregated it with Pandas, and exported a CSV for Power BI visualization. The pipeline is modular so the collectors can be replaced with other APIs or web scrapers and the database swapped for MySQL/Postgres for production." 
