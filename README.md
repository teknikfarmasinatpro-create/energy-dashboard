# ⚡ Energy Monitoring Dashboard

A comprehensive Streamlit-based dashboard for monitoring and analyzing energy consumption across multiple facilities and departments.

## Features

### 📊 Dashboard Capabilities

1. **Upload & Process Data**
   - Upload CSV or XLSX files directly
   - Automatic data parsing and validation
   - Support for multiple departments and energy types

2. **Overview Tab**
   - Total baseline energy metrics
   - Department count and months recorded
   - Energy type summary
   - Baseline comparison charts by department

3. **Detailed Analysis Tab**
   - Department-specific energy consumption
   - Monthly energy breakdown by type
   - Comparison with baseline targets
   - Interactive data tables

4. **Min/Max Analysis Tab** 
   - Highest and lowest baseline consumption
   - Peak energy type identification
   - Department rankings
   - Comparative analysis across all data

5. **Energy Mix Tab**
   - Pie chart showing energy type distribution
   - Breakdown by Electric, Coal, Gas, Diesel
   - Department-wise energy mix stacked bar chart
   - Percentage distribution summary

6. **Import Data Tab**
   - Current data status and preview
   - Instructions for adding new months (Jul-Dec 2026)
   - Download current data as CSV
   - Template guidance for data format

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/teknikfarmasinatpro-create/energy-dashboard.git
cd energy-dashboard
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running Locally

```bash
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`

### Deploying to Streamlit Cloud

1. Push code to GitHub repository
2. Go to [Streamlit Cloud](https://streamlit.io/cloud)
3. Click "New app" and select your repository
4. Streamlit will automatically deploy your app
5. Share the public URL with your team

## Data Format

### Required Columns
- **SEU** (Strategic Energy Unit): Department identifier
- **Department Name**: Food 1, Food 2, Natpro, Pharma 1, Pharma 2, Pharma 3
- **Base Line 2025 (TOE)**: Target baseline in Ton of Oil Equivalent
- **Monthly Data**: For each month, provide four columns:
  - Electric Used (TOE)
  - Coal Used (TOE)
  - Gas Used (TOE)
  - Diesel Used (TOE)

### Example Structure
```
Department | Baseline | Jan Electric | Jan Coal | Jan Gas | Jan Diesel | Feb Electric | ...
-----------|----------|--------------|----------|---------|------------|--------------|----
Food 1     | 51       | 19.94        | 60.71    | -       | -          | 18.33        | ...
Food 2     | 58       | 19.71        | -        | 32.1    | 5.88       | 20.99        | ...
```

## Current Data Status

### Available Data
- **Time Period**: January - June 2026
- **Departments**: 6 facilities
- **Energy Types**: 4 types (Electric, Coal, Gas, Diesel)
- **Baseline Reference**: 2025

### Ready for Expansion
The dashboard is prepared to accept additional data:
- **July - December 2026**: Upload enhanced files with additional months
- **Auto-Update**: Simply upload new file, dashboard recalculates automatically

## How to Add New Data (July-December 2026)

1. **Obtain Current Template**
   - Download CSV from "Import Data" tab
   - Or use your existing file format

2. **Add New Columns**
   - For July 2026: Electric, Coal, Gas, Diesel columns
   - Repeat for August through December

3. **Fill in Values**
   - Enter consumption data in TOE (Ton of Oil Equivalent)
   - Use "-" or leave blank for unused energy types

4. **Upload to Dashboard**
   - Use file upload in sidebar
   - Dashboard auto-refreshes with new analysis

5. **View Updated Analysis**
   - All charts and metrics update automatically
   - New months included in trend analysis

## Key Metrics Explained

### TOE (Ton of Oil Equivalent)
- Standard unit for measuring energy consumption
- Allows comparison between different energy sources
- 1 TOE = 41.868 GJ (Gigajoules)

### Base Line
- Target or expected energy consumption for 2025
- Used as reference for performance comparison
- Helps identify efficiency improvements

### Energy Types
- **Electric**: Electricity consumption (kWh converted to TOE)
- **Coal**: Coal usage (measured in TOE)
- **Gas**: Natural gas consumption (measured in TOE)
- **Diesel**: Diesel fuel consumption (measured in TOE)

## Analytics & Insights

### Overview Analysis
- Total energy consumption by department
- Baseline compliance status
- Monthly trend identification

### Min/Max Analysis
- Peak consumption identification
- Lowest consumption tracking
- Department performance ranking
- Energy efficiency insights

### Energy Mix Analysis
- Distribution of energy sources
- Proportion of each energy type
- Department-specific mix variations
- Cost optimization opportunities

## Browser Compatibility

- Chrome (recommended)
- Firefox
- Safari
- Edge

## Troubleshooting

### File Upload Issues
- Ensure file is CSV or XLSX format
- Verify column headers match expected format
- Check for special characters in headers

### Data Not Appearing
- Verify department names match expected list
- Confirm numerical values are valid numbers
- Check for empty rows in data

### Slow Performance
- Reduce number of files being processed
- Close other browser tabs
- Clear browser cache

## Support & Contributions

For issues or suggestions, please open an issue on GitHub.

## Future Enhancements

Planned features for future releases:
- [ ] Multiple file simultaneous upload
- [ ] Data export to PDF reports
- [ ] Email notifications for threshold breaches
- [ ] Predictive analytics for energy forecasting
- [ ] Integration with external data sources
- [ ] User authentication and role-based access
- [ ] Advanced filtering and custom date ranges

## License

This project is open source and available for internal use.

## Contact

For questions or support, contact the Energy Management Team.

---

**Last Updated**: 2024
**Status**: Active Development
**Version**: 1.0.0