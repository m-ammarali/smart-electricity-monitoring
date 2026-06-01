import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from langchain_core.tools import tool
from datetime import datetime, timedelta


@tool
def get_today_datetime(offset_days: int = 0) -> dict:
    """
    USE THIS TOOL FOR ALL DATE/TIME QUERIES.

    This tool returns date, month, year, and time.

    IMPORTANT USAGE RULES:
    - Use when user asks for:
        • current time/date
        • today
        • tomorrow
        • next day / next date
        • yesterday
        • any relative date (e.g. "in 2 days", "after 3 days")

    PARAMETERS:
    - offset_days:
        0  = today
        1  = tomorrow
        -1 = yesterday
        n  = future/past shift

    NEVER ask user for date clarification if this tool can resolve it.
    """

    now = datetime.now()
    target = now + timedelta(days=offset_days)

    return {
        "date": target.day,
        "month": target.month,
        "year": target.year,
        "time": target.strftime("%H:%M:%S")
    }