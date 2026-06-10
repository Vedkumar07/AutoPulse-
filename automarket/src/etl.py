import os
import sqlite3
import pandas as pd
from .collectors import nhtsa_collector
from .db import db

OUTPUT_CSV = os.path.join(os.path.dirname(__file__), '..', 'output', 'vehicles_cleaned.csv')


def run(limit=50):
    db.init_db()
    conn = sqlite3.connect(db.DB_PATH)
    makes = nhtsa_collector.get_all_makes(limit=limit)
    for m in makes:
        db.insert_make(conn, int(m['Make_ID']), m['Make_Name'])
        models = nhtsa_collector.get_models_for_make_id(m['Make_ID'])
        for mod in models:
            db.insert_model(conn, int(m['Make_ID']), mod.get('Model_Name'))
    conn.commit()

    # Simple cleaning + aggregation with pandas
    df_makes = pd.read_sql_query('SELECT * FROM makes', conn)
    df_models = pd.read_sql_query('SELECT * FROM models', conn)
    conn.close()

    df = df_models.merge(df_makes, on='make_id')
    df.rename(columns={'make_name': 'make'}, inplace=True)

    # Drop rows with null model names
    df = df[df['model_name'].notnull()]

    # Aggregation: count models per make
    agg = df.groupby('make').model_name.nunique().reset_index()
    agg.columns = ['make', 'unique_model_count']

    # Save cleaned table and aggregation
    os.makedirs(os.path.dirname(OUTPUT_CSV), exist_ok=True)
    df.to_csv(OUTPUT_CSV, index=False)
    agg.to_csv(OUTPUT_CSV.replace('.csv', '_agg.csv'), index=False)
    print('Wrote', OUTPUT_CSV)


if __name__ == '__main__':
    run(limit=40)
