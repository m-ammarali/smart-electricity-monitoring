#!/usr/bin/env python3
"""
Migration script to import existing CSV data into the SQLite database.
Run this once to migrate historical data from CSV to DB.
"""

import pandas as pd
from pathlib import Path
from utils.create_database import upsert_meter_reading, init_database

def migrate_csv_to_db():
    """Migrate existing CSV data to database."""
    csv_path = Path('meter-data/smart_meter_live.csv')
    if not csv_path.exists():
        print("No CSV file found to migrate.")
        return
    
    print("Loading CSV data...")
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return
    
    if df.empty:
        print("CSV is empty, nothing to migrate.")
        return
    
    # Check for actual CSV column names (lowercase)
    required_columns = ['date', 'time', 'month', 'year', 'temp', 'humidity', 'hourly_units', 
                       'today_units', 'month_units', 'peak', 'current_slab', 'current_rate', 
                       'today_bill', 'month_bill']
    
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        print(f"CSV missing required columns: {missing_columns}")
        print(f"Available columns: {df.columns.tolist()}")
        return
    
    print(f"Migrating {len(df)} records to database...")
    
    # Convert Peak column to boolean if it's string
    if df['peak'].dtype == 'object':
        df['peak'] = df['peak'].map({'True': True, 'False': False, True: True, False: False})
    
    # Insert each row using upsert (handles duplicates)
    success_count = 0
    error_count = 0
    for idx, row in df.iterrows():
        try:
            upsert_meter_reading(row.to_dict())
            success_count += 1
            if (idx + 1) % 100 == 0:
                print(f"  Migrated {idx + 1}/{len(df)} records...")
        except Exception as e:
            error_count += 1
            if error_count <= 5:  # Print first 5 errors only
                print(f"Error inserting row {idx}: {e}")
            continue
    
    print(f"\nMigration completed!")
    print(f"  ✓ Successfully inserted: {success_count} records")
    if error_count > 0:
        print(f"  ✗ Failed: {error_count} records")

if __name__ == "__main__":
    init_database()
    migrate_csv_to_db()