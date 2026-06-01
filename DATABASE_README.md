# Database Integration for Smart Electricity Monitoring

This project now uses SQLite database for efficient storage and retrieval of hourly meter data, while keeping JSON for billing state.

## Database Structure

### File Location
- Database: `data/meter_readings.db`
- SQLite format for local storage and fast queries

### Table: meter_readings
```sql
CREATE TABLE meter_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,              -- Date in YYYY-MM-DD format
    time TEXT NOT NULL,              -- Time in HH:MM:SS format
    month INTEGER NOT NULL,          -- Month number (1-12)
    year INTEGER NOT NULL,           -- Year
    units_used REAL NOT NULL,        -- kWh consumed in this hour
    today_units REAL NOT NULL,       -- Total kWh for today
    month_units REAL NOT NULL,       -- Total kWh for month
    peak BOOLEAN NOT NULL,           -- Whether this hour is peak
    current_slab TEXT NOT NULL,      -- Billing slab (e.g., "1-100")
    current_rate REAL NOT NULL,      -- Rate per kWh for current slab
    today_bill REAL NOT NULL,        -- Total bill for today
    month_bill REAL NOT NULL,        -- Total bill for month
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Indexes
- `idx_date` on `date` column for fast date-based queries
- `idx_month_year` on `month, year` for monthly aggregations

## Data Flow

### Real-time Data Collection
1. **Simulator** (`simulator.py`):
   - Generates hourly consumption data
   - Inserts into database via `insert_meter_reading()`
   - Also saves to CSV as backup

### Data Retrieval
2. **Dashboard** (`ui/app.py` via `ui_helpers.py`):
   - Loads data from database via `load_meter_data_from_db()`
   - Falls back to CSV if database unavailable
   - Uses optimized queries for date ranges and aggregations

### State Management
3. **Billing State** (`data/meter_data.json`):
   - Stores current billing totals and rates
   - Fast access for latest information
   - Persisted separately for quick dashboard loads

## Database Functions

### Core Functions (`utils/database.py`)
- `init_database()`: Creates tables and indexes
- `insert_meter_reading(row)`: Adds new hourly reading
- `load_meter_data_from_db()`: Loads all historical data
- `get_recent_readings(limit)`: Gets latest N readings
- `get_data_for_date_range(start, end)`: Date-filtered data

## Migration

To migrate existing CSV data to database:
```bash
python migrate_to_db.py
```

This will:
- Read `data/smart_meter_live.csv`
- Insert all records into database
- Preserve all historical data

## Performance Benefits

### Before (CSV-only)
- File I/O for every read operation
- Full file scan for date filtering
- Memory-intensive for large datasets
- Slow aggregations

### After (Database + JSON)
- Indexed queries for instant filtering
- Efficient date range selections
- JSON for instant latest state access
- Scalable for years of data
- Fast aggregations with SQL

## Usage Examples

### Query Recent Data
```python
from utils.database import get_recent_readings
recent = get_recent_readings(100)  # Last 100 readings
```

### Query Date Range
```python
from utils.database import get_data_for_date_range
from datetime import date
data = get_data_for_date_range(date(2024, 1, 1), date(2024, 1, 31))
```

### Manual Database Access
```python
import sqlite3
conn = sqlite3.connect('data/meter_readings.db')
cursor = conn.cursor()

# Example: Daily totals for January 2024
cursor.execute('''
    SELECT date, SUM(units_used) as daily_total
    FROM meter_readings
    WHERE month = 1 AND year = 2024
    GROUP BY date
    ORDER BY date
''')
results = cursor.fetchall()
conn.close()
```

## Backup Strategy

- **CSV Backup**: Simulator still writes to CSV as fallback
- **Database Export**: Can export to CSV anytime
- **JSON State**: Critical billing state in JSON for quick recovery

## Maintenance

### Database Size
Monitor `data/meter_readings.db` size. SQLite handles millions of records efficiently.

### Vacuum (Optional)
To reclaim space after deletions:
```sql
VACUUM;
```

### Backup
Copy `data/meter_readings.db` file for backup.