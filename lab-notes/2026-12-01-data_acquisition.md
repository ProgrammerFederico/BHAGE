# M4.2 — Data Acquisition & Curation: Lab Notes

**Initialization Date:** 2026-12-01  
**Updated Date:** 2026-12-04  
**Project:** BHAGE  
**Milestone:** M4 — Phage Host Prediction v0.1  
**Task:** M4.2 — Data Acquisition & Curation (#16)  
**Status:** In progress — metadata retrieval prototype implemented

## Program / Task

`bhage/data_acquisition.py` — Programmatic retrieval and standardization of NCBI bacteriophage metadata for EXP-001.

## Goal

Develop a reproducible method for acquiring bacteriophage genomes and corresponding metadata associated with Bacillus and Streptomyces. Establish traceable records, validate host associations and genome quality, and prepare a reliable candidate collection for downstream dataset construction and machine learning.

## 30 Second Session Observation

- Initially struggled with accessing values within nested dictionaries and lists returned by the API.
- Breaking the response into individual variables made its structure easier to understand.
- Became more comfortable accessing dictionary values independently after practicing with EInfo and ESearch.
- Made significant progress understanding the difference between a list index and the actual value retrieved during iteration.
- Successfully combined multiple previously learned Python concepts to automate metadata retrieval for multiple phages.

## What Worked

- Used the `requests` library to communicate with NCBI's Entrez E-utilities.
- Used EInfo to inspect database information and practice navigating nested JSON responses.
- Constructed request parameters using dictionaries rather than manually assembling URLs.
- Used ESearch to retrieve nucleotide record identifiers and ESummary to retrieve corresponding metadata.
- Chained API requests by using an identifier returned by ESearch as the input to ESummary.
- Accessed individual metadata dictionaries using dynamically retrieved record IDs.
- Extracted host information from the pipe-delimited `subtype` and `subname` fields using `.split()`, `zip()`, and `.update()` with AI-assisted guidance.
- Standardized five metadata fields: phage name (currently the record title), accession version, genome length, completeness, and reported host.
- Implemented a for loop to retrieve metadata for five separate records and stored the resulting dictionaries in `all_metadata` using `.append()`.
- Simplified unnecessary conversions between string and integer record identifiers.

## What Didn't Work

- Initially attempted to navigate nested JSON structures using dictionary keys and list indexes incorrectly.
- Confused the HTTP Response object with decoded JSON data before applying `.json()`.
- Initially searched for `Bacillus` instead of `Bacillus phage`, producing millions of broadly matching nucleotide records.
- Used `=` rather than `:` when defining a dictionary key/value pair.
- Initially attempted to use the record ID as a list index, resulting in an out-of-range error. Realized that the for loop already provides the actual ID.
- Temporarily converted IDs from strings to integers and back to strings, although the original string was already suitable as a dictionary key.
- Attempted to access `host` directly before transforming the pipe-delimited metadata fields.
- The `title` field contains additional annotations, including `UNVERIFIED`, rather than only the phage name.
- Initial rate-limiting attempt called `sleep()` directly after importing the `time` module, causing a Pylance undefined-variable warning. Correct module-qualified access and delay placement remain to be tested.

## What I Learned

- The difference between EInfo (database information), ESearch (record discovery), ESummary (record summaries), and EFetch (record retrieval).
- How URL query parameters are generated from a Python dictionary through `requests.get()`.
- The difference between an HTTP response and its decoded JSON contents.
- How to navigate nested dictionaries and lists using keys and indexes.
- How to use variables as dynamic dictionary keys instead of hardcoding identifiers.
- The difference between iterating through list values and retrieving values by index.
- How to pair corresponding values from two lists using `zip()` and transform them into accessible dictionary entries.
- How to collect standardized records as a list of dictionaries.
- The difference between a successful API response and scientifically validated biological data.
- Why rate limiting is necessary when repeatedly requesting information from an external API.

## Scientific / Architectural Decisions

- Preserve accession numbers with their version suffixes for traceability.
- Use reported host metadata rather than relying solely on the organism name or search term to assign host labels.
- Treat broad search results as candidates, not as validated training data.
- Keep the original record title available for quality screening while extracting a separate organism name in a future revision.
- Review records flagged `UNVERIFIED` before determining their eligibility; none of the five exploratory records has been accepted into EXP-001.
- Verify genome completeness, nucleotide quality, and host-genus association before final dataset inclusion.
- Preserve raw metadata separately from standardized records in the next revision; the current implementation modifies the retrieved dictionary in place.
- Introduce a planned 0.5-second delay before each ESummary request for the current sequential prototype. Rate limiting and error handling must be verified before scaling.

## Testing Results

| Test | Result |
|---|---|
| EInfo request and nested JSON navigation | Passed (manual) |
| ESearch request and extraction of record IDs | Passed (manual) |
| ESummary request and JSON decoding | Passed (manual) |
| Dynamic metadata lookup | Passed (manual) |
| Extraction of five standardized metadata fields | Passed (manual; title used as name) |
| Multi-phage metadata retrieval | 5/5 records retrieved |
| Simplified string-based record ID lookup | Passed (manual) |
| API rate limiting | Pending correction and verification |
| Missing metadata and quality filtering | Not implemented |
| Genomic sequence acquisition | Not implemented |

### Exploratory Retrieval Results

Search: `Bacillus phage` in `nuccore`; `retmax=5`. The exploratory ESearch response reported 1,665 matching records. This count does not represent validated or unique eligible genomes.

| Accession | Phage | Reported length (bp) | Reported host |
|---|---|---:|---|
| QB260929.1 | PJNB067 | 14,019 | Bacillus subtilis |
| QB260928.1 | PJNB066 | 14,179 | Bacillus subtilis |
| QB260927.1 | PJNB065 | 19,298 | Bacillus subtilis |
| QB260926.1 | PJNB064 | 37,366 | Bacillus subtilis |
| QB260925.1 | PJNB063 | 42,958 | Bacillus subtilis |

**Current result:** Five candidate metadata records were successfully retrieved and standardized. All five were reported as complete but flagged `UNVERIFIED` in their titles. No sequences have been downloaded or independently validated, and no records have been approved for model training. No automated acquisition tests have been reported yet.

## Next Steps

- [x] Establish initial NCBI API integration.
- [x] Retrieve candidate record identifiers using ESearch.
- [x] Retrieve and standardize metadata using ESummary.
- [x] Implement multi-record retrieval and storage in a list of dictionaries.
- [ ] Correct and verify API rate limiting.
- [ ] Handle missing fields, inconsistent host metadata, empty search results, and failed API requests.
- [ ] Preserve original record metadata and separate the organism name from the title.
- [ ] Define a reproducible acquisition method and final metadata schema.
- [ ] Establish scientifically justified inclusion and exclusion criteria in accordance with EXP-001.
- [ ] Evaluate batch retrieval and acquire candidate genomic sequences and metadata for both host genera.
- [ ] Validate genome quality and host-genus labels, preserve source provenance, and document curation decisions.
- [ ] Develop automated acquisition tests and prepare the candidate dataset for M4.3.
