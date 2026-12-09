import requests
import time


# Information Ledger
# Parameters: db, retmode, term, retmax
# Corresponding values bank: nuccore, taxonomy, json, bacillus phage
# Which database to access? db -> taxonomy
# What format to return information in? retmode -> json
# How to specify what we're looking for? -> term
# How to pick number of returned items? -> retmax

# Einfo - tells us about a database
# ESearch - Searches for records within a database
# EFetch - Retrieves the records themselves

parameters = {
    "db": "nuccore",
    "retmode": "json",
    "term": "Bacillus phage",
    "retmax": "5"
}


endpoint_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

start_time = time.monotonic()
response = requests.get(endpoint_url, params = parameters)
response_data = response.json()

#print(response_data)

#print(response.url)
'''
# response_data / database_info contain a dictionary, and database_records contains a list which holds a dictionary.
database_info = response_data["einforesult"]

database_records = database_info["dbinfo"]
database_record = database_records[0]

database_name = database_record["dbname"]
print(database_name)
'''

search_results = response_data["esearchresult"]
time.sleep(0.5)

record_ids = search_results["idlist"]
#print(f"{search_results},\n\n ID list: {record_ids}")


all_metadata = []
for record in record_ids:

    summary_parameters = {
        "db": "nuccore",
        "retmode": "json",
        "id": record
    }

    end_time = time.monotonic()
    elapsed_time = end_time - start_time
    print(elapsed_time)
    start_time = end_time

    summary_endpoint_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
    summary_response = requests.get(summary_endpoint_url, params = summary_parameters)

    foundflag = False
    status_code = [503, 200]

    for attempt in range(2):
        try:
            summary_response = requests.get(summary_endpoint_url, params = summary_parameters, timeout = 5)
            if summary_response.status_code == 200:
                print("Request successful")
                foundflag = True
                status_code = status_code[attempt]
                break
            else:
                print("Request failed.")
                status_code = status_code[attempt]
        except requests.exceptions.RequestException as e:
            print("Request failed.")
        if attempt == 0:
            time.sleep(3)

    if not foundflag: continue

    time.sleep(0.5)
    summary_response_data = summary_response.json()
    #print(summary_response_data)

    summary_results = summary_response_data["result"]
    phage_metadata = summary_results[record]


    print(record, type(record))
    #print(phage_metadata)

    phage_name = phage_metadata.get("title") or None
    phage_accession = phage_metadata.get("accessionversion") or None
    phage_genome_length = phage_metadata.get("slen")
    phage_completeness = phage_metadata.get("completeness") or None
    #phage_host = phage_metadata["host"]
    sub_keys = (phage_metadata.get("subtype") or "").split("|")
    sub_vals = (phage_metadata.get("subname") or "").split("|")
    if len(sub_vals) == len(sub_keys) and all(sub_keys):
        phage_metadata.update(zip(sub_keys, sub_vals))
    else:
        print(f"WARNING: Metadata length mismatch for record {record}")
    phage_host = phage_metadata.get("host") or None


    curated_metadata = {
        "phage_name": phage_name,
        "phage_accession": phage_accession,
        "phage_genome_length": phage_genome_length,
        "phage_completeness": phage_completeness,
        "phage_host": phage_host
    }

    all_metadata.append(curated_metadata)



print(all_metadata)
#print(curated_metadata)
