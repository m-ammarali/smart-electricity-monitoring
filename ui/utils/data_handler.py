import json
import pandas as pd
from datetime import datetime, timedelta, date
import os
import sys

# Add root to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from config import meter_json, meter_csv, meter_settings

# File paths
METER_DATA_PATH = meter_json
METER_SETTINGS_PATH = meter_settings
METER_CSV_PATH = meter_csv


def load_meter_data():
    """Load current meter data from JSON"""
    if os.path.exists(METER_DATA_PATH):
        with open(METER_DATA_PATH, 'r') as f:
            return json.load(f)
    return {}


def load_meter_settings():
    """Load meter settings from JSON"""
    if os.path.exists(METER_SETTINGS_PATH):
        with open(METER_SETTINGS_PATH, 'r') as f:
            return json.load(f)
    return {
        "monthly_preset": "Low 200",
        "monthly_target": 500,
        "daily_preset": 10
    }


def load_meter_csv():
    """Load historical meter data from CSV"""
    if os.path.exists(METER_CSV_PATH):
        df = pd.read_csv(METER_CSV_PATH)
        df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'])
        return df
    return pd.DataFrame()


def save_meter_settings(settings):
    """Save meter settings to JSON"""
    os.makedirs(os.path.dirname(METER_SETTINGS_PATH), exist_ok=True)
    with open(METER_SETTINGS_PATH, 'w') as f:
        json.dump(settings, f, indent=4)


def get_daily_usage_by_hour(days=1):
    """Get hourly usage for the past N days"""
    df = load_meter_csv()
    if df.empty:
        return pd.DataFrame()
    
    df_json = load_meter_data()
    df_date = df_json.get('date')
    date_time = f'{df_date}'
    
    # Get the last N days of data
    df['date'] = pd.to_datetime(df['date'])
    today = pd.to_datetime(date_time)
    start_date = today - timedelta(days=days)
    
    df_filtered = df[(df['date'] >= start_date) & (df['date'] <= today)].copy()
    
    return df_filtered


def get_hourly_usage_today():
    """Get hourly breakdown for today"""
    df = load_meter_csv()
    if df.empty:
        return pd.DataFrame()
    
    df_json = load_meter_data()
    df_date = df_json.get('date')
    date_time = f'{df_date}'
    
    today = pd.to_datetime(date_time)
    df['date'] = pd.to_datetime(df['date'])
    df_today = df[df['date'] == today].copy()
    
    if df_today.empty:
        return pd.DataFrame()
    
    # Parse time and create hour column
    df_today['hour'] = pd.to_datetime(df_today['time'], format='%H:%M').dt.hour
    
    # Aggregate by hour, keeping hourly_units and peak status
    hourly = df_today.groupby('hour').agg({
        'hourly_units': 'sum',  # Sum all units in that hour
        'peak': 'first',  # Peak status for that hour
    }).reset_index()

    hourly['is_max'] = hourly['hourly_units'] == hourly['hourly_units'].max()

    return hourly


def get_daily_units_trend(days=7):
    """Get daily total units for past N days"""
    df = get_daily_usage_by_hour(days=days)
    if df.empty:
        return pd.DataFrame()
    
    df['date'] = pd.to_datetime(df['date'])
    # Get daily consumption by looking at last hour of each day
    daily = df.groupby('date').agg({
        'today_units': 'max',  # Max daily units (last recorded value for the day)
        'month_units': 'last',  # Last month units value
    }).reset_index()
    
    daily.rename(columns={'today_units': 'daily_units'}, inplace=True)
    daily['date_str'] = daily['date'].dt.strftime('%Y-%m-%d')
    
    return daily


def calculate_daily_stats():
    """Calculate daily statistics"""
    data = load_meter_data()
    
    return {
        'today_units': data.get('today_units', 0),
        'today_bill': data.get('today_bill', 0),
        'month_units': data.get('month_units', 0),
        'month_bill': data.get('month_bill', 0),
        'current_slab': data.get('current_slab', '1-100'),
        'current_rate': data.get('current_rate', 13.48),
        'temperature': data.get('temp', 0),
        'humidity': data.get('humidity', 0),
    }


def calculate_peak_units_today():
    """Calculate peak units consumed today (sum of hourly_units during peak hours)"""
    hourly = get_hourly_usage_today()
    if hourly.empty:
        return 0.0
    
    # Sum hourly_units for all peak hours
    peak_hours = hourly[hourly['peak'] == True]
    sum_peak_units = peak_hours['hourly_units'].sum()
    
    return round(sum_peak_units, 2)


def calculate_normal_units_today():
    """Calculate normal (non-peak) units consumed today"""
    hourly = get_hourly_usage_today()
    if hourly.empty:
        return 0
    
    peak_hours = hourly[hourly['peak']==False]
    sum_peak_units = peak_hours['hourly_units'].sum()
    
    return round(sum_peak_units, 2)

