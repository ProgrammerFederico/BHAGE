import requests


# Information Ledger
# Parameters: db, retmode
# Corresponding values: taxonomy, json
# Which database to access? db -> taxonomy
# What format to return information in? retmode -> json


complete_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/einfo.fcgi?db=taxonomy&retmode=json"

response = requests.get(complete_url)
print(response)

response_data = response.json()
#print(response_data)
#print(type(response_data))
#print(response_data.keys())

database_info = response_data["einforesult"]
#print(f"Keys: {database_info}")
print(database_info.keys())