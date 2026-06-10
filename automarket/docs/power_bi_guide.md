Power BI Guide — Automobile Market Analytics Dashboard

Quick connection options
- CSV: import `output/vehicles_cleaned.csv` (Get Data → Text/CSV).
- SQLite: use an ODBC or the "Microsoft Access Database Engine" workaround; prefer exporting to a staging SQL database (MySQL/Postgres) for refresh.
- SQL (recommended): point Power BI to MySQL/Postgres for scheduled refresh via gateway.

Suggested data model
- `makes` table: `make_id`, `make_name`
- `models` table: `model_id`, `make_id`, `model_name`
- Relationship: `models.make_id` → `makes.make_id` (one-to-many)

Report pages and visuals
1. Overview
  - Visuals: Bar chart `Unique Models by Make` (sorted desc), KPI card `Total Makes`, table sample rows.
2. Make Detail
  - Drill-through or slicer for `make_name`, show list of models and `unique_model_count`.
3. Comparative Trends (if time-series data added)
  - Line chart for monthly sales/registrations (requires extra data source).

Example measures (DAX)
- TotalMakes = DISTINCTCOUNT(makes[make_id])
- TotalModels = DISTINCTCOUNT(models[model_id])
- UniqueModelsByMake = DISTINCTCOUNT(models[model_name])
- ModelsPerMake = COUNTROWS(RELATEDTABLE(models))

Best practices
- Use a staging database (MySQL/Postgres) rather than CSV for scheduled refresh.
- Create date tables if you add time-series data.
- Keep heavy transforms in the ETL (Pandas) — Power BI should be used mainly for aggregation and visuals.

Scheduling & deployment
- For SQL sources: configure Power BI Gateway and schedule refresh (daily/hourly as needed).
- For CSV-based pipelines: push the CSV to a cloud location (Azure Blob / S3) and connect Power BI to that.

Interview talking points
- "I prepared a modular ETL that writes cleaned data to SQL/CSV. I connected Power BI to that data, implemented measures (DISTINCTCOUNT, aggregations), and built a dashboard showing model diversity and market concentration by make. The pipeline can be extended to include listings (CarDekho/Cars24) and weather overlays to analyze location-based demand."

Optional next steps
- Create a sample Power BI `.pbix` outlining the three pages above (I can provide step-by-step screenshots or export if you want).
