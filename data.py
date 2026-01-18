import requests
import pandas as pd

def get_covid_data():
    """
    Fetch COVID-19 data from API
    Returns a pandas DataFrame
    """
    print("Fetching COVID-19 data...")
    
    # API URL for country-wise data
    url = "https://disease.sh/v3/covid-19/countries"
    
    try:
        # Get data from API
        response = requests.get(url)
        data = response.json()
        
        # Convert to DataFrame
        df = pd.DataFrame(data)
        
        # Select only important columns
        df = df[['country', 'cases', 'deaths', 'recovered', 'active', 'tests']]
        
        print(f"Data fetched successfully! Total countries: {len(df)}")
        return df
        
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

# Test the function
if __name__ == "__main__":
    data = get_covid_data()
    if data is not None:
        print(data.head())