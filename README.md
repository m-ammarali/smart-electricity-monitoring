# Smart Electricity Monitoring - Streamlit Dashboard

A modern, responsive dashboard built with Streamlit for real-time electricity monitoring and consumption tracking.

## Features

### 📊 Dashboard Page (Stats)
- **Today's Summary**: 4 key metric cards showing daily units, monthly units, daily bill, and monthly bill
- **Monthly Targets**: Visual ring charts for monthly remaining units and daily target comparison
- **Usage Analytics**: 
  - Daily usage trend graph (7/30 days or custom)
  - Hourly usage breakdown with color-coded bars (Normal/High/Peak)
- **Billing Information**: Normal units, peak units, slab category, and slab rate
- **Environmental Conditions**: Real-time temperature and humidity data

### ⚙️ Settings Page
- **Monthly Target Configuration**: Choose from presets (Low 200, Medium 400, Standard 600, High 800) or set custom
- **Daily Preset Configuration**: Set daily consumption targets
- **Easy Save**: All settings are instantly saved and applied

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Steps

1. **Navigate to the UI folder**:
```bash
cd ui
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Running the Dashboard

```bash
streamlit run app.py
```

The dashboard will be available at `http://localhost:8501`

## Project Structure

```
ui/
├── app.py                          # Main home page
├── requirements.txt                # Python dependencies
├── assets/
│   └── style.css                   # Modern blue & white styling
├── pages/
│   ├── 1_📊_Stats.py              # Dashboard analytics page
│   └── 2_⚙️_Settings.py           # Meter settings configuration
└── utils/
    ├── __init__.py
    └── data_handler.py             # Data loading and processing utilities
```

## Data Sources

The dashboard pulls data from:
- `meter-data/meter_data.json` - Current meter readings
- `meter-data/meter_settings.json` - User settings and presets
- `meter-data/smart_meter_live.csv` - Historical hourly data

## Styling

The dashboard uses a modern **Blue & White** color scheme with:
- Primary Blue: `#1e3a8a`
- Accent Blue: `#0ea5e9`
- Clean, minimal card design
- Smooth animations and transitions
- Responsive layout for different screen sizes

## Features in Detail

### Color-Coded Hourly Usage
- 🔵 **Blue Bars**: Normal hours (regular consumption)
- 🔴 **Red Bars**: High usage hours (elevated consumption)
- 🟢 **Green Bars**: Peak hours (maximum consumption)

### Monthly Target Tracking
- Ring charts showing used vs remaining units
- Daily target comparison with savings/exceeded indicator
- Automatic calculation based on preset configuration

### Daily Usage Trends
- Selectable date ranges (Last 7 Days, Last 30 Days, Custom)
- Line chart with area fill for easy visualization
- Hover information for detailed readings

## Tips for Users

1. **Set Realistic Targets**: Based on your household size and climate conditions
2. **Monitor Peak Hours**: Shift non-essential activities to off-peak times
3. **Check Trends**: Use daily trends to identify consumption patterns
4. **Review Settings**: Periodically update your targets and presets
5. **Track Progress**: Compare your usage against monthly goals

## API Integration

The dashboard integrates with:
- FastAPI backend at `http://localhost:8000`
- CSV data from meter readings
- JSON configuration files

## Customization

### Adding Custom Styling
Edit `assets/style.css` to modify colors, spacing, or animations.

### Modifying Data Paths
Update the file paths in `utils/data_handler.py` if your data structure changes.

### Adding New Pages
Create new `.py` files in the `pages/` folder. Streamlit automatically makes them available.

## Troubleshooting

### Dashboard not loading data
- Check if `meter-data/meter_data.json` exists
- Verify paths in `utils/data_handler.py`

### Styling not applying
- Clear Streamlit cache: `streamlit cache clear`
- Restart the app

### Graphs not displaying
- Ensure pandas and plotly are installed
- Check CSV file format and data integrity

## Requirements

See `requirements.txt` for complete list:
- streamlit (UI framework)
- pandas (Data manipulation)
- plotly (Interactive charts)
- numpy (Numerical operations)

## Performance

- Auto-refresh every 60 seconds
- Efficient data caching
- Responsive across all devices

## Support

For issues or feature requests, contact the development team.

---

**Version**: 1.0  
**Last Updated**: May 2026  
**Status**: Production Ready ✅
