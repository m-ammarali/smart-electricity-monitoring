import pandas as pd
from datetime import datetime, timedelta
import time
from utils.meter_class import SmartMeter
from utils.save_meterdata import save_meter_data
from utils.create_database import upsert_meter_reading, init_database
from config import meter_csv

def run_meter():
    # Initialize database
    init_database()
    
    meter = SmartMeter()

    for row in meter.simulate(startover=False, jump_hours=1):
        df = pd.DataFrame([row])

        # Save to CSV (for backup/compatibility and UI data retrieval)
        save_meter_data(df, meter_csv)
        
        # Save to database with upsert (replace if exists for same date/time)
        upsert_meter_reading(row)
        
        print(row)

        time.sleep(5)  # Adjust sleep time as needed

if __name__ == "__main__":
    run_meter()