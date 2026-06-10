"""
Exploratory data analysis and a tiny pipeline for automarket dataset.
Produces sample plots and a small trained artifact (toy classifier) for demonstration.
"""
import os
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib

ROOT = Path(__file__).resolve().parents[1]
INPUT_CSV = ROOT / 'automarket' / 'output' / 'vehicles_cleaned.csv'
OUTPUT_DIR = ROOT / 'automarket' / 'output'
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_data(path=INPUT_CSV):
    df = pd.read_csv(path)
    return df


def inspect_data(df):
    print('Shape:', df.shape)
    print(df.head())
    print(df.info())
    print(df.describe(include='all'))


def clean_and_feature_engineer(df):
    # Drop null model names
    df = df[df['model_name'].notnull()].copy()
    # Example derived features
    df['model_name_len'] = df['model_name'].str.len()
    df['make_lower'] = df['make'].str.lower()
    # Toy target: whether model name is short (<=10 chars)
    df['is_short'] = (df['model_name_len'] <= 10).astype(int)
    return df


def aggregate_and_plot(df):
    agg = df.groupby('make').model_name.nunique().reset_index()
    agg.columns = ['make', 'unique_model_count']
    agg = agg.sort_values('unique_model_count', ascending=False)
    # Save aggregation
    agg.to_csv(OUTPUT_DIR / 'vehicles_agg_sample.csv', index=False)

    # Plot top 20 makes
    top = agg.head(20)
    plt.figure(figsize=(10,6))
    sns.barplot(data=top, y='make', x='unique_model_count', palette='viridis')
    plt.title('Top 20 Makes by Unique Model Count')
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'top_makes.png')
    plt.close()
    print('Saved plot to', OUTPUT_DIR / 'top_makes.png')


def train_toy_model(df):
    # Use simple numeric feature(s)
    X = df[['model_name_len']].fillna(0)
    y = df['is_short']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('clf', RandomForestClassifier(n_estimators=50, random_state=42))
    ])
    pipeline.fit(X_train, y_train)
    preds = pipeline.predict(X_test)
    acc = accuracy_score(y_test, preds)
    cm = confusion_matrix(y_test, preds)
    print('Toy model accuracy:', acc)
    print('Confusion matrix:\n', cm)

    # Save the pipeline
    joblib.dump(pipeline, OUTPUT_DIR / 'toy_pipeline.joblib')
    print('Saved pipeline to', OUTPUT_DIR / 'toy_pipeline.joblib')
    return pipeline


def main():
    if not INPUT_CSV.exists():
        raise FileNotFoundError(f"Input CSV not found: {INPUT_CSV}\nRun the ETL first: python -m automarket.src.etl")
    df = load_data()
    inspect_data(df)
    df = clean_and_feature_engineer(df)
    aggregate_and_plot(df)
    train_toy_model(df)


if __name__ == '__main__':
    main()
