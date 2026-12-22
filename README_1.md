# World Bank Dashboard with Python and Power BI

An interactive Power BI dashboard on economic, social, health, technology and environment indicators, using data from the World Bank API.

## How it works
`fetch_worldbank.py` runs inside Power BI as a Python data source. It downloads indicators from 2016 onwards, removes regional and world aggregates, and Power BI builds the report tables from the result.

## Questions explored
- Economic and social overview
- Health spending by region
- Trends in socio-economic indicators
- Internet access compared with immunization and unemployment
- Countries with the most and least poverty reduction
- Relationships between health indicators
- Health spending and life expectancy

## Files
| File | Purpose |
|---|---|
| `API_Data_1.pbix` | Power BI report |
| `fetch_worldbank.py` | Data download script |
| `API_Data_1.ipynb` | Exploratory analysis |
| `requirements.txt` | Python libraries |

## Run it
1. Install Python (64-bit) and Power BI Desktop.
2. Run `pip install -r requirements.txt`.
3. Open `API_Data_1.pbix`, check the Python folder under Options > Python scripting, and click Refresh.

## Limitations
- Most indicators are annual, so the data is not real-time.
- Poverty data is sparse. Countries with only one year of data cannot show a real change.
- Correlations in the charts do not prove cause.

Data source: [World Bank Open Data](https://data.worldbank.org/)
