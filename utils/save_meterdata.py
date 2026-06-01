import os
import pandas as pd
import json
from config import meter_csv, meter_json

def save_meter_data(df, file_path):
    """
    Save smart meter row data into CSV and JSON.
    Automatically handles:
    - folder creation
    - missing file
    - empty file
    - missing/wrong headers
    """

    os.makedirs("meter-data", exist_ok=True)
    json_path = meter_json

    expected_cols = list(df.columns)

    def should_write_header():
        # File not exists
        if not os.path.exists(file_path):
            return True

        # File exists but empty
        if os.path.getsize(file_path) == 0:
            return True

        try:
            old_df = pd.read_csv(file_path, nrows=1)

            # Header mismatch
            if list(old_df.columns) != expected_cols:
                return True

            return False

        except:
            return True

    write_header = should_write_header()

    if write_header:
        df.to_csv(
            file_path,
            mode="w",
            header=write_header,
            index=False
        )

    else:
        df.to_csv(
        file_path,
        mode="a",
        header=write_header,
        index=False
        )

    # Save to JSON
    row_dict = df.iloc[0].to_dict()
    with open(json_path, 'w') as f:
        json.dump(row_dict, f, indent=2)
