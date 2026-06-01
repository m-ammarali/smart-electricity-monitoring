#!/usr/bin/env python3
"""
Migration script to import existing CSV data into the SQLite database.
Run this once to migrate historical data from CSV to DB.
"""

import pandas as pd
from pathlib import Path
from utils.create_database import insert_meter_reading, init_database

def migrate_csv_to_db():
    """Migrate existing CSV data to database."""
    csv_path = Path('D:\\smart-electricity-monitoring\\data\\smart_meter_live.csv')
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
    
    required_columns = ['Date', 'Time', 'Month', 'Year', 'Units_Used', 'Today_Units', 
                       'Month_Units', 'Peak', 'Current_Slab', 'Current_Rate', 
                       'Today_Bill', 'Month_Bill']
    
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        print(f"CSV missing required columns: {missing_columns}")
        return
    
    print(f"Migrating {len(df)} records to database...")
    
    # Convert Peak column to boolean if it's string
    if df['Peak'].dtype == 'object':
        df['Peak'] = df['Peak'].map({'True': True, 'False': False, True: True, False: False})
    
    # Insert each row
    for _, row in df.iterrows():
        try:
            insert_meter_reading(row.to_dict())
        except Exception as e:
            print(f"Error inserting row: {e}")
            continue
    
    print("Migration completed successfully!")

if __name__ == "__main__":
    init_database()
    migrate_csv_to_db()