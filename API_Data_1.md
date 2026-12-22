```python
import numpy as np
import pandas as pd

!pip install requests
```

```python
import requests
```

```python
# importing the countries
url = "https://api.worldbank.org/v2/country?format=json&per_page=300"

response = requests.get(url)
response.status_code
```

```python
data = response.json()
print(data[0])
print(len(data))

# 1 - metadata
# 2- Actual data
```

```python
countries = data[1]
countries = pd.DataFrame(countries)
```

```python
countries["lendingType"][6]
```

```python
countries["region"] = countries["region"].apply(lambda x: x["value"])
```

```python
countries["incomeLevel"] = countries["incomeLevel"].apply(lambda x: x["value"])
```

```python
countries["lendingType"] = countries["lendingType"].apply(lambda x: x["value"])
```

```python
countries.drop(columns=["adminregion", "capitalCity"], inplace=True)
```

```python
countries["region"].unique()
```

```python
countries.rename(columns={"iso2Code": "country_id"}, inplace=True)
```

```python
countries[countries["region"] == "Aggregates"]
```

```python
# code for indicators
# API endpoint
base_url = "https://api.worldbank.org/v2/indicator?format=json"

# Send GET request
response = requests.get(base_url)

# Check HTTP status code
response.status_code
```

```python
indicatiors_data = response.json()
```

```python
indicatiors_data[0]
```

```python
pd.DataFrame(indicatiors_data[1])
```

```python
all_dfs = []
for i in range(1,526):
    url = f"https://api.worldbank.org/v2/indicators?format=json&per_page=500&page={i}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        if len(data) < 2:
            print(f"No data at page{i}")

        indicators = data[1]
        df = pd.DataFrame([{"id": item["id"],
                            "name": item["name"]}for item in indicators])

        all_dfs.append(df)
        print(f"Page {i}: {len(df)} indicators collected")
    else:
        print(f"Failed to fetch page {i},status code {response.status_code}")
```

```python
final_df= pd.concat(all_dfs, ignore_index=True)
```

```python
final_df.to_csv("final_df.csv")
```

```python
# extract value for various indicators under the domain for each country
```

```python
indicator_groups = {
    "economic_activity_growth": [
        "NY.GDP.MKTP.KD.ZG",   # GDP growth (annual %)
        "NY.GDP.PCAP.CD"       # GDP per capita (current US$)
    ],

    "labour_market_indicators": [
        "SL.UEM.TOTL.ZS",      # Unemployment, total (% of labour force)
        "SL.UEM.1524.ZS",      # Unemployment, youth (% ages 15-24)
        "SL.TLF.TOTL.IN"       # Labour force, total (number of people)
    ],

    "trade_globalization": [
        "NE.EXP.GNFS.CD",      # Exports of goods and services (current US$)
        "NE.IMP.GNFS.CD"       # Imports of goods and services (current US$)
    ],

    "poverty_inequality": [
        "SI.POV.NAHC",         # Poverty headcount ratio at national poverty lines (% of population)
        "SI.POV.GINI"          # Gini index
    ],

    "environmental_indicators": [
        "EG.FEC.RNEW.ZS",      # Renewable energy consumption (% of total final energy consumption)
        "AG.LND.FRST.ZS"       # Forest area (% of land area)
    ],

    "health_indicators": [
        "SP.DYN.LE00.IN",      # Life expectancy at birth, total (years)
        "SP.DYN.IMRT.IN",      # Infant mortality rate (per 1,000 live births)
        "SH.H2O.BASW.ZS",      # People using at least basic drinking water services (% of population)
        "SH.XPD.CHEX.GD.ZS",   # Current health expenditure (% of GDP)
        "SH.IMM.IDPT",         # Immunization, DPT (% of children ages 12-23 months)
        "SH.IMM.MEAS",         # Immunization, measles (% of children ages 12-23 months)
        "SH.STA.MMRT",         # Maternal mortality ratio (modeled estimate, per 100,000 live births)
        "SH.DTH.COMM.ZS",      # Deaths from communicable diseases and maternal, prenatal and nutrition conditions (% of total)
        "SH.TBS.INCD",         # Incidence of tuberculosis (per 100,000 people)
        "SH.STA.BRTC.ZS",      # Births attended by skilled health staff (% of total)
        "SP.POP.65UP.TO.ZS",   # Population ages 65 and above (% of total population)
        "SH.HIV.INCD.ZS"       # HIV incidence (per 1,000 uninfected population ages 15-49)
    ],

    "technology_indicators": [
        "IT.NET.USER.ZS",      # Individuals using the Internet (% of population)
        "IT.CEL.SETS.P2"       # Mobile cellular subscriptions (per 100 people)
    ]
}
```

```python
for category, indicators in indicator_groups.items():
    print(f"\n{category}")

    for indicator in indicators:
        print(repr(indicator))
```

```python
for i, j in indicator_groups.items():
    print(j)
```

```python
# base_url= f"https://api.worldbank.org/countries/all/indicators/{}?format=json&per_page=1000&page={}"
```

```python
import time
import requests
import pandas as pd

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# World Bank API URL
base_url = (
    "https://api.worldbank.org/v2/country/all/"
    "indicator/{}"
)

# Store category DataFrames
category_dataframes = {}

# Create HTTP session with automatic retries
session = requests.Session()

retry_strategy = Retry(
    total=5,
    connect=5,
    read=5,
    backoff_factor=2,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://", adapter)
session.mount("http://", adapter)

# Required DataFrame columns
required_columns = [
    "country_id",
    "country_value",
    "indicator_id",
    "indicator_name",
    "year",
    "value"
]

for category, indicators in indicator_groups.items():

    print(f"\nFetching information for category: {category}")

    all_dfs_for_category = []

    for indicator_code in indicators:

        print(f"\nFetching indicator: {indicator_code}")

        page = 1

        while True:

            url = base_url.format(indicator_code)

            params = {
                "format": "json",
                "per_page": 500,
                "page": page
            }

            try:

                response = session.get(
                    url,
                    params=params,
                    timeout=60
                )

                response.raise_for_status()

                data = response.json()

            except requests.exceptions.RequestException as e:

                print(
                    f"Failed after retries: "
                    f"{indicator_code}, page {page}: {e}"
                )

                break

            except ValueError:

                print(
                    f"Invalid JSON response: {indicator_code}"
                )

                break

            # Check API response
            if not isinstance(data, list) or len(data) < 2:

                print(
                    f"No observations available: {indicator_code}"
                )

                break

            metadata = data[0]
            records = data[1]

            if not records:
                break

            # Convert API response into DataFrame
            df = pd.json_normalize(records)

            if not all(
                col in df.columns
                for col in [
                    "country.id",
                    "country.value",
                    "indicator.id",
                    "indicator.value",
                    "date",
                    "value"
                ]
            ):

                print(
                    f"Unexpected response structure: {indicator_code}"
                )

                break

            # Select and rename columns
            df = df[
                [
                    "country.id",
                    "country.value",
                    "indicator.id",
                    "indicator.value",
                    "date",
                    "value"
                ]
            ].rename(columns={

                "country.id": "country_id",
                "country.value": "country_value",
                "indicator.id": "indicator_id",
                "indicator.value": "indicator_name",
                "date": "year"

            })

            # Convert year into numeric format
            df["year"] = pd.to_numeric(
                df["year"],
                errors="coerce"
            )

            # Filter observations after 2015
            df = df[df["year"] > 2015]

            if not df.empty:

                all_dfs_for_category.append(df)

            total_pages = metadata.get("pages", 1)

            print(
                f"Page {page}/{total_pages} processed "
                f"for {indicator_code}"
            )

            # Stop after the final page
            if page >= total_pages:
                break

            page += 1

            time.sleep(0.5)

        # Small pause between indicators
        time.sleep(1)

    # Combine category DataFrames
    if all_dfs_for_category:

        combined_df = pd.concat(
            all_dfs_for_category,
            ignore_index=True
        )

        combined_df = combined_df.drop_duplicates(
            subset=[
                "country_id",
                "indicator_id",
                "year"
            ]
        )

        category_dataframes[category] = combined_df

        print(
            f"\nTotal rows collected for "
            f"{category}: {len(combined_df)}"
        )

    else:

        # Create an empty DataFrame with the correct columns
        category_dataframes[category] = pd.DataFrame(
            columns=required_columns
        )

        print(
            f"\nNo data collected for {category}"
        )

session.close()

print("\nData fetching completed!")
```

```python
economic_activity = category_dataframes.get("economic_activity_growth", pd.DataFrame())
labour_market_jobs = category_dataframes.get("labour_market_indicators", pd.DataFrame())
trade_globalization = category_dataframes.get("trade_globalization", pd.DataFrame())
poverty_inequality = category_dataframes.get("poverty_inequality", pd.DataFrame())
environmental_indicators = category_dataframes.get("environmental_indicators", pd.DataFrame())
health_indicators = category_dataframes.get("health_indicators", pd.DataFrame())
technology_indicators = category_dataframes.get("technology_indicators", pd.DataFrame())
```

```python
# Merge only when data is available

economic = pd.merge(
    economic_activity, countries,
    on="country_id", how="inner"
) if not economic_activity.empty else pd.DataFrame()

labour_market = pd.merge(
    labour_market_jobs, countries,
    on="country_id", how="inner"
) if not labour_market_jobs.empty else pd.DataFrame()

trade = pd.merge(
    trade_globalization, countries,
    on="country_id", how="inner"
) if not trade_globalization.empty else pd.DataFrame()

poverty = pd.merge(
    poverty_inequality, countries,
    on="country_id", how="inner"
) if not poverty_inequality.empty else pd.DataFrame()

environment = pd.merge(
    environmental_indicators, countries,
    on="country_id", how="inner"
) if not environmental_indicators.empty else pd.DataFrame()

health = pd.merge(
    health_indicators, countries,
    on="country_id", how="inner"
) if not health_indicators.empty else pd.DataFrame()

technology = pd.merge(
    technology_indicators, countries,
    on="country_id", how="inner"
) if not technology_indicators.empty else pd.DataFrame()
```

```python
economic.drop(columns=["indicator_id", "name", "id"], inplace=True)
labour_market.drop(columns=["indicator_id", "name", "id"], inplace=True)
trade.drop(columns=["indicator_id", "name", "id"], inplace=True)
poverty.drop(columns=["indicator_id", "name", "id"], inplace=True)
environment.drop(columns=["indicator_id", "name", "id"], inplace=True)
health.drop(columns=["indicator_id", "name","id"], inplace=True)
technology.drop(columns=["indicator_id", "name","id"], inplace=True)

```

```python
economic.to_csv("economic.csv")
labour_market.to_csv("labour_market.csv")
poverty.to_csv("poverty.csv")
trade.to_csv("trade.csv")
environment.to_csv("environment.csv")
health.to_csv("health.csv")
technology.to_csv("technology.csv")

```

```python
health
```

```python
# Examine missing values for each indicator

for category, df in category_dataframes.items():

    print("\n" + "=" * 60)
    print(category.upper())
    print("=" * 60)

    missing_summary = (
        df.groupby("indicator_name")["value"]
        .agg(
            Total_Observations="size",
            Missing_Values=lambda x: x.isna().sum(),
            Available_Values=lambda x: x.notna().sum()
        )
    )

    missing_summary["Missing_Percentage"] = (
        missing_summary["Missing_Values"]
        / missing_summary["Total_Observations"]
    ) * 100

    print(missing_summary.round(2))
```

```python
df_wide = health.pivot_table(index=['country_value', 'year'],
                            columns='indicator_name',
                            values='value'
                            )
```

```python
corr = df_wide.corr()
import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(16, 16), facecolor="none")
ax = sns.heatmap(
     corr,
     annot=True,
     cmap="coolwarm",
     cbar_kws={"label": "Correlation"},
     annot_kws={"fontsize": 14, "fontweight": "bold"}
)

plt.title( "Relationship Between Various Health Indicators")

# Adjust axis labels
ax.tick_params(axis="x", labelsize=14)
ax.tick_params(axis="y", labelsize=14)
plt.show()

```

```python
df_pivot = health.pivot(
    index=["country_value", "year"],
    columns="indicator_name",
    values="value"
).reset_index()

plt.figure(figsize=(12, 8), facecolor="none")

ax = sns.regplot(
    data=df_pivot,
    x="Current health expenditure (% of GDP)",
    y="Life expectancy at birth, total (years)",
    scatter_kws={"alpha": 0.5, "s": 40},
    line_kws={"color": "red", "lw": 2}
)

plt.title("Relationship between Expenditure and Life Expectancy")
plt.xlabel("Current Health Expenditure (% of GDP)")
plt.ylabel("Life Expectancy at Birth")
plt.grid(True)
plt.show()
```

```python

```