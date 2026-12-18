# Week 8 Part 1 - calling real web API
# I kept forgetting to add timeout at first!
import requests

# github api link
api_url = "https://api.github.com/orgs/python"

try:
    my_response = requests.get(api_url, timeout=10)
    print("Status code:", my_response.status_code)

    if my_response.status_code == 200:
        data = my_response.json()
        print("Organisation name:", data.get("name", "unknown"))
        print("Public repositories count:", data.get("public_repos", "unknown"))
    else:
        print("Failed to get data from api")

except requests.exceptions.Timeout:
    print("Request timed out, server took too long to reply")
except Exception as err:
    print("Something went wrong:", err)# Week 8 Part 2 - download csv file from web
# learnt to use StringIO to stop ssl error!
import requests
import pandas as pd
from io import StringIO

csv_link = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"

try:
    file_response = requests.get(csv_link, timeout=10)
    print("CSV status code:", file_response.status_code)

    if file_response.status_code == 200:
        csv_text = file_response.text
        data_frame = pd.read_csv(StringIO(csv_text))

        print("\nFirst 5 rows of dataset:")
        print(data_frame.head())
        print("\nTotal rows:", len(data_frame))
        print("\nColumn names:")
        print(data_frame.columns.tolist())

        # simple tidy up the table
        cleaned_df = data_frame.dropna()
        print("\nRows after removing missing values:", len(cleaned_df))

    else:
        print("Could not download the csv file")

except requests.exceptions.Timeout:
    print("CSV download timed out")
except Exception as err2:
    print("Error while downloading file:", err2)