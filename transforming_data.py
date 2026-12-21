import pandas as pd
import jinja2

# Importing The Raw_data:
raw_data = pd.read_csv(r"C:\Users\Jaime Manzueta\Startup-Funding-Analysis\raw_data\us_startup_funding_2019_2026_sample.csv").convert_dtypes()
print("Information Of The Raw Data----------------------------")
print(raw_data.info())
print("\n")

# Showing the first 10 companies from the dataset to see the dataset
print(raw_data.head(10))
print("\n")





# Inspect Structure & Data Types-----------------------------------------------------------------------------------

"""
(cleaning phase)

Detect duplicates
Check for fully duplicated rows.
Check duplicates on a key like id (the round ID), which should be unique.
Check for the same company, date, and stage appearing twice, since that could be a repeated funding round.
Decide whether to keep the first occurrence or inspect them manually before removing.


Handle missing data
Look at the percentage missing per column, not just counts.
Decide column by column: drop the rows, fill with a value, or leave as missing.
Pay special attention to amount_usd and amount_status. Missing amounts may be legitimately undisclosed, so keep that distinction rather than filling with zero.


Fix data types
Convert announced_date to a real datetime.
Make sure year_announced and founded_year are integers.
Make categorical columns (stage, sector, state) category types.



Standardize text
Trim whitespace and fix inconsistent capitalization in company names, cities, sectors, and stages.
Look for variants of the same value (e.g., “Series A” vs “series a”).



Validate the data
Check for impossible values: negative amounts, founded years after the announcement year, future dates.
Check that year_announced matches the year in announced_date.
Look at outliers in amount_usd.



Save the cleaned file
Export to a separate clean_data folder so your raw data stays untouched.
"""

# Dropping columns
dropped_columns = raw_data.drop(columns=["company_domain","news_mentions","news_source","news_url","news_excerpt","fliar_profile_url"])

# Changing the columns names 
new_columns_name = {
    "round_id": "id",
    "company_name": "company_name",
    "announced_date": "announced_date",
    "year": "year_announced",
    "country": "country",
    "city": "city",
    "state": "state",
    "sector": "company_sector",
    "founded_year": "founded_year",
    "stage": "stage",
    "amount_usd": "amount_usd",
    "amount_status": "amount_status",
    "lead_investor": "lead_investor",
    "investor_count": "investor_count",
    "fliar_profile_url": "fliar_profile_url"
}


data = dropped_columns.rename(columns=new_columns_name)
print(data)

print("\n")

# How many rows are in the new table 
length_of_row = len(data)
print(f"max count rows in the new table: ",length_of_row)
print("\n")

# Dectecting duplicating data 
print("Detecting Duplicated Data")
print(data.duplicated().sum())




print("\n")

# Dectecting missing data 
print("Detecting Missing Data")
print(data.isna().sum())

print("\n")

# Look at the percentage missing per column, not just counts.
print(f"city: {data['city'].isna().mean() * 100:.2f}%")
print(f"state: {data['state'].isna().mean() * 100:.2f}%")
print(f"company_sector: {data['company_sector'].isna().mean() * 100:.2f}%")
print(f"amount_usd: {data['amount_usd'].isna().mean() * 100:.2f}%")
print(f"lead_investor: {(data['lead_investor'].isna().sum() / len(data)) * 100:.2f}%")


# Decide column by column: drop the rows, fill with a value, or leave as missing.

    # Remove missing amount_usd rows

data.dropna(subset="amount_usd")


    # Trim extra spaces in text columns: Remove any accidental leading or trailing blank spaces from lead_investor, city, state, and company_sector.
def check_for_whitespaces(columns):
    check_whitespaces = data[columns].str.contains(r'/s', na=False)
    return len(check_whitespaces)


print(f"checking if company_name has whitespace: ", check_for_whitespaces("company_name"))
print(f"checking if amount_status has whitespace: ", check_for_whitespaces("amount_status"))
print(f"checking if lead_investor has whitespace: ", check_for_whitespaces("lead_investor"))
print(f"checking if country has whitespace: ", check_for_whitespaces("country"))



    # Fill missing text values with "Unknown": Replace empty cells in those four text columns with the word "Unknown" so you preserve the rest of the row's data without breaking groupings or charts.

is_missing_text = data['lead_investor'].isna() | data['lead_investor'].str.fullmatch(r'\s*', na=False)
print(is_missing_text)


"""


After cleaning: the analysis phase

Exploratory analysis
Summary statistics on funding amounts.
Counts by year, stage, sector, and state.






Questions to answer
How has total funding changed from 2019 to 2026?
Which sectors and states attract the most money?
What’s the typical deal size per stage?
Who are the most active lead investors?
Does investor count relate to funding amount?
How long are companies typically operating (announced year minus founded year) before raising each stage?






Visualization
Trend lines for funding over time, bar charts for sector and state comparisons, and a distribution plot for deal sizes (consider a log scale, since funding is heavily skewed).

"""