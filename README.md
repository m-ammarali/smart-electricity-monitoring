# ⚡ Smart Electricity Monitoring System

A comprehensive real-time electricity consumption monitoring system with data analysis, AI-powered insights, and predictive analytics. This system uses smart meter simulation, SQLite database storage, and a Streamlit-based interactive dashboard.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Database](#database)
- [API & Tools](#api--tools)
- [Development](#development)

## ✨ Features

- **Real-Time Monitoring**: Track electricity consumption with hourly granularity
- **Smart Meter Simulation**: Generate realistic meter readings based on seasonal patterns
- **Data Persistence**: SQLite database with CSV backup for historical data
- **Interactive Dashboard**: Streamlit-based web UI with multiple analysis pages
- **AI Agent Integration**: AI-powered insights using integrated agent tools
- **Peak/Off-Peak Tracking**: Distinguish between peak and normal usage hours
- **Billing Analysis**: Automatic billing calculation based on consumption slabs
- **Environmental Integration**: Temperature and humidity data collection
- **Predictive Analytics**: Consumption forecasting (coming soon)
- **Customizable Settings**: Configure targets, presets, and monitoring parameters

## 📁 Project Structure

```
smart-electricity-monitoring/
├── agent/                          # AI Agent module
│   ├── __init__.py
│   ├── agent.py                    # Main agent logic
│   └── tools/
│       ├── __init__.py
│       ├── current_datetime.py     # DateTime tool
│       └── electricity_forecast_tool.py  # Forecasting tool
│
├── database/                       # Database files (generated at runtime)
│   └── meter_readings.db
│
├── meter-data/                     # Raw meter data
│   ├── meter_data.json             # Current meter state (JSON)
│   ├── meter_settings.json         # User settings and targets
│   └── smart_meter_live.csv        # Live CSV data (UI source)
│
├── prediction_model/               # ML prediction module
│   ├── __init__.py
│   └── predictor.py                # Prediction logic
│
├── ui/                             # Streamlit UI
│   ├── app.py                      # Home page & navigation
│   ├── assets/
│   │   ├── __init__.py
│   │   └── style.css               # UI styling
│   ├── data/                       # UI-specific data cache
│   ├── meter-data/                 # UI data files
│   ├── pages/
│   │   ├── Agent.py                # AI Agent page
│   │   ├── Settings.py             # Configuration page
│   │   └── Stats.py                # Dashboard & analytics
│   └── utils/
│       ├── __init__.py
│       └── data_handler.py         # Data loading & processing
│
├── utils/                          # Core utilities
│   ├── __init__.py
│   ├── create_database.py          # Database operations
│   ├── meter_class.py              # SmartMeter class
│   ├── save_meterdata.py           # Data persistence
│   └── weather_fetcher.py          # Weather data integration
│
├── config.py                       # Configuration & file paths
├── simulator.py                    # Meter simulator (runnable)
├── migrate_to_db.py                # Database migration script
├── testing_functions.ipynb         # Testing notebook
├── requirements.txt                # Python dependencies
├── .gitignore                      # Git ignore rules
├── DATABASE_README.md              # Database documentation
└── README.md                       # This file
```

### Key Directories

| Directory | Purpose |
|-----------|---------|
| `agent/` | AI agent with integrated tools for intelligent insights |
| `ui/` | Streamlit web application with interactive pages |
| `utils/` | Core utility functions and data handling |
| `database/` | SQLite database storage |
| `meter-data/` | Raw data files (CSV, JSON) |
| `prediction_model/` | Machine learning models for forecasting |

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd smart-electricity-monitoring
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Initialize the database**
```bash
python -c "from utils.create_database import init_database; init_database()"
```

### Running the Application

#### Start the Streamlit Dashboard
```bash
cd ui
streamlit run app.py
```

The dashboard will be available at `http://localhost:8501`

#### Start the Meter Simulator
Two methods:

**Method 1: Using Streamlit UI**
- Open the dashboard at `http://localhost:8501`
- Click the **▶️ Start Simulator** button in the sidebar
- Check the terminal for simulator output

**Method 2: Command Line**
```bash
python simulator.py
```

This will generate hourly meter readings and store them in:
- SQLite database (`database/meter_readings.db`)
- CSV file (`meter-data/smart_meter_live.csv`)

## 💻 Usage

### Web Dashboard Pages

**Home Page** (`app.py`)
- Overview of the system
- Feature highlights
- Getting started guide

**Data Analysis** (`pages/Stats.py`)
- Real-time consumption metrics
- Hourly usage breakdown with color-coding
- Daily and monthly trends
- Billing information and calculations
- Environmental data (temperature/humidity)

**Settings** (`pages/Settings.py`)
- Configure monthly consumption targets
- Set daily presets
- Customize monitoring parameters

**Agent** (`pages/Agent.py`)
- AI-powered insights and recommendations
- Intelligent queries about consumption patterns
- Predictive analytics

### Database Operations

**View Database Contents**
```python
from utils.create_database import load_meter_data_from_db
df = load_meter_data_from_db()
print(df)
```

**Get Recent Readings**
```python
from utils.create_database import get_recent_readings
recent = get_recent_readings(limit=100)
```

**Query Date Range**
```python
from utils.create_database import get_data_for_date_range
from datetime import date

data = get_data_for_date_range(date(2026, 5, 1), date(2026, 5, 31))
```

## ⚙️ Configuration

### Config File (`config.py`)

Define file paths for data storage:
```python
meter_json = 'path/to/meter_data.json'
meter_csv = 'path/to/smart_meter_live.csv'
meter_settings = 'path/to/meter_settings.json'
```

### Meter Settings (`meter-data/meter_settings.json`)

```json
{
  "daily_target": 10.0,
  "monthly_target": 300.0,
  "daily_preset": 20
}
```

### Environment Variables

Create a `.env` file in the project root:
```
DATABASE_URL=sqlite:///database/meter_readings.db
LOG_LEVEL=INFO
```

## 🗄️ Database

### Schema

The SQLite database contains a single main table:

**meter_readings**
- `id`: Primary key
- `date`: Reading date (YYYY-MM-DD)
- `time`: Reading time (HH:MM)
- `month`: Month number (1-12)
- `year`: Year
- `units_used`: Hourly consumption (kWh)
- `today_units`: Daily cumulative (kWh)
- `month_units`: Monthly cumulative (kWh)
- `peak`: Boolean flag for peak hour
- `current_slab`: Consumption slab (e.g., "1-100")
- `current_rate`: Rate per unit (Rs/kWh)
- `today_bill`: Daily bill amount
- `month_bill`: Monthly bill amount
- `created_at`: Timestamp

### Data Synchronization

- **CSV**: Primary source for UI, auto-updated with each simulator run
- **Database**: Persistent storage with upsert logic (replaces readings with same date/time)
- **JSON**: Current meter state snapshot

## 🔧 API & Tools

### SmartMeter Class
```python
from utils.meter_class import SmartMeter

meter = SmartMeter()
row = meter.build_meter_row()  # Get current reading as dict
```

### Data Handler
```python
from ui.utils.data_handler import load_meter_data, load_meter_settings

data = load_meter_data()        # Load from CSV
settings = load_meter_settings() # Load user settings
```

### Agent Tools
- `current_datetime`: Get current date/time
- `electricity_forecast_tool`: Forecast consumption
- Additional custom tools can be added in `agent/tools/`

## 🔄 Data Flow

```
SmartMeter (simulator)
    ↓
    ├→ Save to CSV (meter-data/smart_meter_live.csv)
    ├→ Save to JSON (meter-data/meter_data.json)
    └→ Upsert to DB (database/meter_readings.db)
         ↓
    UI Dashboard (reads from CSV)
    ↓
    Display & Analysis
```

## 🧪 Development

### Running Tests
```bash
# Testing notebook with various functions
jupyter notebook testing_functions.ipynb
```

### Database Migration
```bash
# Migrate historical CSV data to database
python migrate_to_db.py
```

### Creating New Pages

1. Create a new file in `ui/pages/`
2. Add sidebar navigation link in `ui/app.py`
3. Import necessary utilities from `ui/utils/data_handler.py`

### Adding Agent Tools

1. Create new tool file in `agent/tools/`
2. Implement the tool function
3. Register in `agent/agent.py`

## 📊 Sample Data

The project includes sample CSV data (`meter-data/smart_meter_live.csv`) with:
- Hourly readings from 2026-05-08 onwards
- Realistic peak/off-peak patterns
- Environmental data (temperature, humidity)
- Billing calculations

## 🐛 Troubleshooting

### Database Issues
- **Foreign Key Error**: Database might be corrupted. Delete `database/meter_readings.db` and reinitialize
- **Lock Error**: Another process is accessing the database. Wait or restart the application

### Simulator Issues
- **No Data Generated**: Ensure `utils/meter_class.py` loads properly
- **CSV Not Updating**: Check file permissions in `meter-data/` directory

### UI Not Loading
- Ensure you're in the `ui/` directory when running Streamlit
- Check CSS file exists at `assets/style.css`

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

Smart Electricity Monitoring System Development Team

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

For issues, questions, or suggestions, please create an issue in the repository.<br>
Linkedin: https://www.linkedin.com/in/m-ammarali/

---

**Last Updated**: June 2026
