import sqlite3
import pandas as pd
from pathlib import Path
from datetime import datetime, date

DB_PATH = Path(__file__).resolve().parents[1] / "database" / "meter_readings.db"

def init_database():
    """Initialize the SQLite database and create tables if they don't exist."""
    DB_PATH.parent.mkdir(exist_ok=True)
    
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    # Create meter_readings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS meter_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            hour INTEGER NOT NULL,
            month INTEGER NOT NULL,
            year INTEGER NOT NULL,
            temp REAL,
            humidity REAL,
            hourly_units REAL NOT NULL,
            today_units REAL NOT NULL,
            month_units REAL NOT NULL,
            peak BOOLEAN NOT NULL,
            current_slab TEXT NOT NULL,
            current_rate REAL NOT NULL,
            today_bill REAL NOT NULL,
            month_bill REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(date, hour)
        )
    ''')
    
    # Create index on date for faster queries
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_date ON meter_readings(date)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_month_year ON meter_readings(month, year)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_date_hour ON meter_readings(date, hour)')
    
    conn.commit()
    conn.close()

def insert_meter_reading(row):
    """Insert a meter reading row into the database."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    # Get values from lowercase column names
    date_val = row.get('date')
    time_val = row.get('time')
    month_val = row.get('month')
    year_val = row.get('year')
    temp_val = row.get('temp')
    humidity_val = row.get('humidity')
    hourly_units_val = row.get('hourly_units') or row.get('units_used') or 0
    today_units_val = row.get('today_units') or 0
    month_units_val = row.get('month_units') or 0
    peak_val = row.get('peak')
    current_slab_val = row.get('current_slab')
    current_rate_val = row.get('current_rate')
    today_bill_val = row.get('today_bill') or 0
    month_bill_val = row.get('month_bill') or 0
    
    # Extract hour from time (format: HH:MM)
    try:
        hour_val = int(time_val.split(':')[0]) if time_val else 0
    except (ValueError, IndexError):
        hour_val = 0
    
    cursor.execute('''
        INSERT INTO meter_readings 
        (date, time, hour, month, year, temp, humidity, hourly_units, today_units, month_units, 
         peak, current_slab, current_rate, today_bill, month_bill)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        date_val,
        time_val,
        hour_val,
        month_val,
        year_val,
        temp_val,
        humidity_val,
        hourly_units_val,
        today_units_val,
        month_units_val,
        peak_val,
        current_slab_val,
        current_rate_val,
        today_bill_val,
        month_bill_val
    ))
    
    conn.commit()
    conn.close()

def upsert_meter_reading(row):
    """Insert or replace a meter reading if it already exists for the same date and hour."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    # Get values from lowercase column names
    date_val = row.get('date')
    time_val = row.get('time')
    month_val = row.get('month')
    year_val = row.get('year')
    temp_val = row.get('temp')
    humidity_val = row.get('humidity')
    hourly_units_val = row.get('hourly_units') or row.get('units_used') or 0
    today_units_val = row.get('today_units') or 0
    month_units_val = row.get('month_units') or 0
    peak_val = row.get('peak')
    current_slab_val = row.get('current_slab')
    current_rate_val = row.get('current_rate')
    today_bill_val = row.get('today_bill') or 0
    month_bill_val = row.get('month_bill') or 0
    
    # Extract hour from time (format: HH:MM)
    try:
        hour_val = int(time_val.split(':')[0]) if time_val else 0
    except (ValueError, IndexError):
        hour_val = 0
    
    cursor.execute('''
        INSERT OR REPLACE INTO meter_readings 
        (date, time, hour, month, year, temp, humidity, hourly_units, today_units, month_units, 
         peak, current_slab, current_rate, today_bill, month_bill, created_at)
        VALUES (
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            ?,
            CURRENT_TIMESTAMP
        )
    ''', (
        date_val,
        time_val,
        hour_val,
        month_val,
        year_val,
        temp_val,
        humidity_val,
        hourly_units_val,
        today_units_val,
        month_units_val,
        peak_val,
        current_slab_val,
        current_rate_val,
        today_bill_val,
        month_bill_val
    ))
    
    conn.commit()
    conn.close()

def load_meter_data_from_db():
    """Load all meter data from database into a pandas DataFrame."""
    conn = sqlite3.connect(str(DB_PATH))
    
    query = '''
        SELECT date, time, month, year, temp, humidity, hourly_units, today_units, month_units,
               peak, current_slab, current_rate, today_bill, month_bill
        FROM meter_readings
        ORDER BY created_at
    '''
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        return pd.DataFrame()
    
    # Add derived columns for convenience
    df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'], errors='coerce')
    df['hour'] = df['datetime'].dt.hour.fillna(0).astype(int)
    df['day'] = df['datetime'].dt.date
    
    return df

def get_recent_readings(limit=1000):
    """Get the most recent meter readings for quick access."""
    conn = sqlite3.connect(str(DB_PATH))
    
    query = f'''
        SELECT date, time, month, year, temp, humidity, hourly_units, today_units, month_units,
               peak, current_slab, current_rate, today_bill, month_bill
        FROM meter_readings
        ORDER BY created_at DESC
        LIMIT {limit}
    '''
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        return pd.DataFrame()
    
    # Add derived columns for convenience
    df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'], errors='coerce')
    df['hour'] = df['datetime'].dt.hour.fillna(0).astype(int)
    df['day'] = df['datetime'].dt.date
    
    return df

def get_data_for_date_range(start_date, end_date):
    """Get meter data for a specific date range."""
    conn = sqlite3.connect(str(DB_PATH))
    
    query = '''
        SELECT date, time, month, year, temp, humidity, hourly_units, today_units, month_units,
               peak, current_slab, current_rate, today_bill, month_bill
        FROM meter_readings
        WHERE date BETWEEN ? AND ?
        ORDER BY created_at
    '''
    
    df = pd.read_sql_query(query, conn, params=(start_date.isoformat(), end_date.isoformat()))
    conn.close()
    
    if df.empty:
        return pd.DataFrame()
    
    # Add derived columns for convenience
    df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'], errors='coerce')
    df['hour'] = df['datetime'].dt.hour.fillna(0).astype(int)
    df['day'] = df['datetime'].dt.date
    
    return df

# Initialize database when module is imported
init_database()