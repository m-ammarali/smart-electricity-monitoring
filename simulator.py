import pandas as pd
from datetime import datetime, timedelta
import time
from utils.meter_class import SmartMeter
from utils.save_meterdata import save_meter_data
from utils.create_database import insert_meter_reading
from config import meter_csv

def run_meter():

    meter = SmartMeter()

    for row in meter.simulate(startover=False, jump_hours=1):
        df = pd.DataFrame([row])

        # Save to CSV (for backup/compatibility) - automatically appends to existing file
        save_meter_data(df, meter_csv)
        
        print(row)

        time.sleep(5)  # Adjust sleep time as needed

if __name__ == "__main__":
    run_meter()