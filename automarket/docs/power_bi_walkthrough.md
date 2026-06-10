Power BI Step-by-step Walkthrough — Automobile Market Analytics

Prerequisites
- Power BI Desktop installed
- Dataset available: `automarket/output/vehicles_cleaned.csv` or a SQL connection

1) Open Power BI Desktop
- File → Get Data → Text/CSV → select `automarket/output/vehicles_cleaned.csv`
- Click `Transform Data` if you want to inspect/clean in Power Query
 - Screenshot: `docs/screenshots/01_get_data.svg`

2) Data preparation (Power Query)
- Remove unwanted columns, trim whitespace, change data types (e.g., `make` → Text)
- Click `Close & Apply`
 - Screenshot: `docs/screenshots/02_power_query.svg`

3) Model view
- Open the Model view: confirm tables and relationships.
- If using separate `makes` and `models` tables, ensure relationship: `models.make_id` → `makes.make_id` (Cardinality: Many-to-one)
 - Screenshot: `docs/screenshots/03_model_view.svg`

4) Create measures (DAX)
- In `models` table, create measures:
  - `TotalMakes = DISTINCTCOUNT(makes[make_id])`
  - `TotalModels = DISTINCTCOUNT(models[model_id])`
  - `UniqueModelsByMake = DISTINCTCOUNT(models[model_name])`
 - Screenshot: `docs/screenshots/04_create_measures.svg`

5) Report — Overview page
- Add visuals:
  - Bar chart: `Unique Models by Make` (Axis: `make`, Value: `UniqueModelsByMake`) — sort desc
  - Card: `TotalMakes`
  - Table: sample `make`, `model_name`
- Formatting: enable data labels, set titles, add tooltips
 - Screenshot: `docs/screenshots/05_overview_page.svg`

6) Report — Make detail page
- Add slicer for `make` (single select) and a table showing all `model_name` entries for the selected make
- Add a drill-through target or bookmark to navigate from Overview
 - Screenshot: `docs/screenshots/06_make_detail.svg`

7) Visual enhancements
- Add conditional formatting to tables (e.g., highlight popular makes)
- Use bookmarks to create a narrative (e.g., "Market concentration")
- Add page-level filters and report theme
 - Screenshot: `docs/screenshots/07_visuals_formatting.svg`

8) Publish & schedule refresh
- Publish → Save to Power BI Service
- For SQL sources: set up On-premises Data Gateway and configure dataset scheduled refresh (daily or hourly)
- For CSV workflow: store CSV in OneDrive/SharePoint or Azure Blob so Power BI Service can refresh automatically
 - Screenshot: `docs/screenshots/08_publish.svg`

9) Talking points for interview
- "I connected Power BI to a cleaned dataset produced by a Python ETL, built DAX measures (DistinctCount), and created drillable report pages showing model diversity by make. I used a staging SQL database for scheduled refresh via Gateway in production."

10) Optional advanced steps
- Add a map visual if you enrich data with location/registrations
- Overlay weather (OpenWeather) by joining on date/location
- Create RLS (Role Level Security) if sharing restricted views

Files to include in repo
- `docs/screenshots/*` (placeholders for exported screenshots)
- `docs/power_bi_guide.md` (already included)

If you want, I can:
- Create and insert placeholder screenshots (annotated) into `docs/screenshots/` for each step, or
- Produce a downloadable checklist PDF of these steps.

Tell me which of the two you prefer and I'll generate it next.