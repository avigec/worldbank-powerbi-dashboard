**Live API Data Integration: World Bank Dashboard with Python & Power BI**

An interactive Power BI dashboard on economic, social, health, technology and environment indicators across countries and regions. A Python script fetches the data from the World Bank API, so no manual CSV downloads are needed.

**How it works**
fetch_worldbank.py runs inside Power BI as a Python data source.
It downloads indicators from 2016 onwards and removes regional and world aggregates.
Power Query splits the data into topic tables.
Power BI visuals and DAX measures answer the questions below.

Data updates when the report is refreshed. Most indicators are annual.

**Questions explored**
**# 	Area	     Question**
1.    Overview	  What are the average GDP per capita, trade value, health spending, GDP growth and land share?
2.	  Regions	    How does health spending (% of GDP) differ by region?
3.	  Trends	    How have forest area, mobile and internet use, inflation, renewable energy and unemployment changed?
4.    Health	    Is higher internet access linked to higher immunization rates?
5.	  Jobs	      Is higher internet access linked to lower unemployment?
6.	  Poverty	    Which 10 countries made the least progress in reducing poverty?
7.	  Poverty	    Which 10 countries made the most progress?
8.	  Health	    How are health indicators correlated with each other?
9.	  Health	    Is higher health spending linked to longer life expectancy?

**Tools**

Python (pandas, requests, seaborn, matplotlib), Power BI, Power Query, DAX, World Bank API

**Files**
**File	                    Purpose**
API_Data_1.pbix	        Power BI report
fetch_worldbank.py	    Data download script
API_Data_1.ipynb	      Exploratory analysis
requirements.txt	      Python libraries

**Run it**
1. Install 64-bit Python and Power BI Desktop (Windows).
2. Run pip install -r requirements.txt.
3. Open API_Data_1.pbix.
4. Check the Python folder under Options > Python scripting.
5. Click Refresh. If memory errors appear, set parallel table loading to one.
Open API_Data_1.pbix.
Check the Python folder under Options > Python scripting.
Click Refresh. If memory errors appear, set parallel table loading to one.

**Data source:** World Bank Open Data


Data source: World Bank Open Data
