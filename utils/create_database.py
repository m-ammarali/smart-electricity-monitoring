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
            month INTEGER NOT NULL,
            year INTEGER NOT NULL,
            units_used REAL NOT NULL,
            today_units REAL NOT NULL,
            month_units REAL NOT NULL,
            peak BOOLEAN NOT NULL,
            current_slab TEXT NOT NULL,
            current_rate REAL NOT NULL,
            today_bill REAL NOT NULL,
            month_bill REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create index on date for faster queries
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_date ON meter_readings(date)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_month_year ON meter_readings(month, year)')
    
    conn.commit()
    conn.close()

def insert_meter_reading(row):
    """Insert a meter reading row into the database."""
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO meter_readings 
        (date, time, month, year, units_used, today_units, month_units, 
         peak, current_slab, current_rate, today_bill, month_bill)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        row['Date'],
        row['Time'],
        row['Month'],
        row['Year'],
        row['Units_Used'],
        row['Today_Units'],
        row['Month_Units'],
        row['Peak'],
        row['Current_Slab'],
        row['Current_Rate'],
        row['Today_Bill'],
        row['Month_Bill']
    ))
    
    conn.commit()
    conn.close()

def load_meter_data_from_db():
    """Load all meter data from database into a pandas DataFrame."""
    conn = sqlite3.connect(str(DB_PATH))
    
    query = '''
        SELECT date, time, month, year, units_used, today_units, month_units,
               peak, current_slab, current_rate, today_bill, month_bill
        FROM meter_readings
        ORDER BY created_at
    '''
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        return pd.DataFrame()
    
    # Rename columns to match expected format
    df = df.rename(columns={
        'units_used': 'Units_Used',
        'today_units': 'Today_Units',
        'month_units': 'Month_Units',
        'current_slab': 'Current_Slab',
        'current_rate': 'Current_Rate',
        'today_bill': 'Today_Bill',
        'month_bill': 'Month_Bill'
    })
    
    # Convert date column to date object
    df['Date'] = pd.to_datetime(df['date'], errors='coerce').dt.date
    df['DateTime'] = pd.to_datetime(df['date'] + ' ' + df['time'], errors='coerce')
    df['Hour'] = df['DateTime'].dt.hour.fillna(0).astype(int)
    df['Day'] = df['DateTime'].dt.date
    df['Month'] = df['month']
    df['Year'] = df['year']
    df['Peak'] = df['peak']
    
    return df

def get_recent_readings(limit=1000):
    """Get the most recent meter readings for quick access."""
    conn = sqlite3.connect(str(DB_PATH))
    
    query = f'''
        SELECT date, time, month, year, units_used, today_units, month_units,
               peak, current_slab, current_rate, today_bill, month_bill
        FROM meter_readings
        ORDER BY created_at DESC
        LIMIT {limit}
    '''
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        return pd.DataFrame()
    
    # Process similar to load_meter_data_from_db
    df = df.rename(columns={
        'units_used': 'Units_Used',
        'today_units': 'Today_Units',
        'month_units': 'Month_Units',
        'current_slab': 'Current_Slab',
        'current_rate': 'Current_Rate',
        'today_bill': 'Today_Bill',
        'month_bill': 'Month_Bill'
    })
    
    df['Date'] = pd.to_datetime(df['date'], errors='coerce').dt.date
    df['DateTime'] = pd.to_datetime(df['date'] + ' ' + df['time'], errors='coerce')
    df['Hour'] = df['DateTime'].dt.hour.fillna(0).astype(int)
    df['Day'] = df['DateTime'].dt.date
    df['Month'] = df['month']
    df['Year'] = df['year']
    df['Peak'] = df['peak']
    
    return df

def get_data_for_date_range(start_date, end_date):
    """Get meter data for a specific date range."""
    conn = sqlite3.connect(str(DB_PATH))
    
    query = '''
        SELECT date, time, month, year, units_used, today_units, month_units,
               peak, current_slab, current_rate, today_bill, month_bill
        FROM meter_readings
        WHERE date BETWEEN ? AND ?
        ORDER BY created_at
    '''
    
    df = pd.read_sql_query(query, conn, params=(start_date.isoformat(), end_date.isoformat()))
    conn.close()
    
    if df.empty:
        return pd.DataFrame()
    
    # Process similar to above
    df = df.rename(columns={
        'units_used': 'Units_Used',
        'today_units': 'Today_Units',
        'month_units': 'Month_Units',
        'current_slab': 'Current_Slab',
        'current_rate': 'Current_Rate',
        'today_bill': 'Today_Bill',
        'month_bill': 'Month_Bill'
    })
    
    df['Date'] = pd.to_datetime(df['date'], errors='coerce').dt.date
    df['DateTime'] = pd.to_datetime(df['date'] + ' ' + df['time'], errors='coerce')
    df['Hour'] = df['DateTime'].dt.hour.fillna(0).astype(int)
    df['Day'] = df['DateTime'].dt.date
    df['Month'] = df['month']
    df['Year'] = df['year']
    df['Peak'] = df['peak']
    
    return df

# Initialize database when module is imported
init_database()