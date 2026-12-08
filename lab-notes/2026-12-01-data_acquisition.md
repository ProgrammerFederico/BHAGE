# M4.2 — Data Acquisition & Curation: Lab Notes

**Initialization Date:** 2026-12-01  
**Updated Date:** 2026-12-07  
**Project:** BHAGE  
**Milestone:** M4 — Phage Host Prediction v0.1  
**Task:** M4.2 — Data Acquisition & Curation (#16)  
**Status:** In progress — metadata retrieval and rate limiting verified; metadata validation tested in isolation; API failure handling under development.

## Program / Task

`bhage/data_acquisition.py` — Programmatic retrieval and standardization of NCBI bacteriophage metadata for EXP-001.

## Goal

Develop a reproducible method for acquiring bacteriophage genomes and corresponding metadata associated with Bacillus and Streptomyces. Establish traceable records, validate host associations and genome quality, and prepare a reliable candidate collection for downstream dataset construction and machine learning.

## 30 Second Session Observation

### Initial API integration (December 1–4)

- Initially struggled with accessing values within nested dictionaries and lists returned by the API.
- Breaking the response into individual variables made its structure easier to understand.
- Became more comfortable accessing dictionary values independently after practicing with EInfo and ESearch.
- Made significant progress understanding the difference between a list index and the actual value retrieved during iteration.
- Successfully combined multiple previously learned Python concepts to automate metadata retrieval for multiple phages.

### Reliability and validation (December 4–7)

- Shifted from retrieving data successfully under normal conditions to considering how the program behaves when information is missing, malformed, or unavailable.
- Practiced defensive dictionary access and validated metadata pairing with isolated test cases rather than relying only on live API responses.
- Measured request intervals rather than assuming that a delay was working correctly.
- Independently assembled the basic retry-loop structure after discussing the necessary Python concepts, with subsequent AI-assisted syntax and API corrections.
- Still working through the interaction between `try`, `except`, `if`, `break`, and code that executes after a handled exception. The retry delay and exhausted-retry behavior are not yet complete.
- Reaffirmed that the purpose of the project is to develop independent reasoning; conceptual hints and unrelated examples are preferable to receiving the implementation directly.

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
- Corrected the module-qualified delay call to `time.sleep(0.5)` and introduced delays accounting for the initial ESearch request and subsequent ESummary requests.
- Used `time.monotonic()` to measure five consecutive request-start intervals; all exceeded the planned 0.5-second minimum in the observed run.
- Developed defensive access to optional metadata fields using `.get()` and `None` for missing or empty string values where appropriate.
- Added structural validation of the parallel metadata key/value lists before pairing them. Unequal lengths and empty keys were rejected in isolated tests; an empty value did not cause otherwise usable information to be discarded.
- Drafted a two-attempt retry loop that checks HTTP status and exits early on success. This is a design/code checkpoint, not a verified implementation.

## What Didn't Work

- Initially attempted to navigate nested JSON structures using dictionary keys and list indexes incorrectly.
- Confused the HTTP Response object with decoded JSON data before applying `.json()`.
- Initially searched for `Bacillus` instead of `Bacillus phage`, producing millions of broadly matching nucleotide records.
- Used `=` rather than `:` when defining a dictionary key/value pair.
- Initially attempted to use the record ID as a list index, resulting in an out-of-range error. Realized that the for loop already provides the actual ID.
- Temporarily converted IDs from strings to integers and back to strings, although the original string was already suitable as a dictionary key.
- Attempted to access `host` directly before transforming the pipe-delimited metadata fields.
- The `title` field contains additional annotations, including `UNVERIFIED`, rather than only the phage name.
- Initial rate-limiting attempt called `sleep()` directly after importing the `time` module, causing a Pylance undefined-variable warning. This was corrected and the sequential prototype timing was subsequently verified.
- Unvalidated `zip()` can silently discard unmatched keys or values when the lists differ in length.
- Requiring all values to be nonempty would unnecessarily discard usable partial metadata; the isolated validation was adjusted to require valid keys and matching lengths instead.
- Initially considered placing the retry loop after an unsuccessful initial request, which could duplicate request logic and exceed the intended attempt count if the loop allowed two additional attempts.
- Used `response_code` rather than the correct `status_code` attribute in the draft retry loop.
- The draft omitted the planned timeout and used a bare `except`, which could conceal unrelated programming errors. Corrections were discussed but not yet shown in a verified integrated run.
- Still reasoning through where the retry delay belongs and how to avoid waiting after the last failed attempt. Handling unsuccessful requests after the loop remains unresolved.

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
- How module-qualified function calls work and why delay placement affects the intervals between requests.
- How a monotonic clock can be used to measure elapsed time without relying on the wall clock.
- How `.get()`, truthiness, short-circuit evaluation, and `None` can support defensive metadata extraction.
- How `zip()` truncates to the shortest iterable and why structural validation must occur before pairing metadata.
- How `all()` evaluates the truthiness of individual elements, and why validating keys differs from requiring every value to be present.
- The value of testing individual edge cases with small, controlled dictionaries before integrating changes into a live API workflow.
- The difference between an unsuccessful HTTP status and a request exception: a server can return a non-200 response without `requests.get()` raising an exception, while a connection failure or timeout can raise one.
- How a bounded loop can represent both the initial request and its retry without duplicating the request logic.
- How `break` exits a loop early, and why a handled exception does not necessarily terminate subsequent execution. Understanding the combined control flow is still in progress.

## Scientific / Architectural Decisions

- Preserve accession numbers with their version suffixes for traceability.
- Use reported host metadata rather than relying solely on the organism name or search term to assign host labels.
- Treat broad search results as candidates, not as validated training data.
- Keep the original record title available for quality screening while extracting a separate organism name in a future revision.
- Review records flagged `UNVERIFIED` before determining their eligibility; none of the five exploratory records has been accepted into EXP-001.
- Verify genome completeness, nucleotide quality, and host-genus association before final dataset inclusion.
- Preserve raw metadata separately from standardized records in the next revision; the current implementation modifies the retrieved dictionary in place.
- Use a 0.5-second minimum request-spacing target for the current sequential prototype. The normal five-interval run was verified; retry paths, batching and current NCBI policies must be addressed before scaling.
- Represent missing optional metadata explicitly rather than inventing values. Missing or ambiguous host metadata does not qualify as a validated host label.
- Reject malformed parallel metadata structures before pairing them. Preserve available partial information when the structure itself is valid; scientific eligibility remains a separate decision.
- Limit the planned retry mechanism to two total attempts (one initial request and one retry). The current working design uses a proposed five-second requests timeout and a three-second delay before an eligible retry, subject to appropriate server retry instructions. These settings are not yet verified in the integrated program; a requests timeout is not a guaranteed total wall-clock limit.
- Distinguish transient request failures from permanent errors, and distinguish ESearch failure (no reliable ID list to process) from ESummary failure (an individual record may be skipped and logged). These are planned behaviors, not completed features.
- Do not allow failed requests or stale response objects to enter the metadata-processing stage. HTTP success alone is insufficient to establish valid response contents.

## Testing Results

| Test | Result |
|---|---|
| EInfo request and nested JSON navigation | Passed (manual) |
| ESearch request and extraction of record IDs | Passed (manual) |
| ESummary request and JSON decoding | Passed (manual) |
| Dynamic metadata lookup | Passed (manual) |
| Extraction of five standardized metadata fields | Passed (manual; title used as name) |
| Multi-phage metadata retrieval | 5/5 records retrieved in exploratory run |
| Simplified string-based record ID lookup | Passed (manual) |
| API rate limiting | Passed (manual timing verification, normal sequential run) |
| Valid metadata key/value pairing | Passed (isolated test) |
| Unequal metadata key/value lengths | Passed — rejected (isolated test) |
| Empty metadata key | Passed — rejected (isolated test) |
| Empty metadata value | Passed — partial information preserved (isolated test) |
| Missing metadata handling | Partial; production integration not reverified |
| Empty search results and malformed API responses | Not verified |
| HTTP status checking, timeout and retries | Draft/design stage; not verified |
| Retry delay and exhausted-retry handling | In progress / not implemented fully |
| Scientific quality filtering | Not implemented |
| Genomic sequence acquisition | Not implemented |

### API rate-limiting verification

The user measured intervals between request starts with `time.monotonic()` during the sequential ESearch → five ESummary prototype run.

| Interval | Elapsed time (s) | Meets 0.5 s target? |
|---|---:|---|
| 1 | 1.078 | Yes |
| 2 | 0.988 | Yes |
| 3 | 1.008 | Yes |
| 4 | 0.945 | Yes |
| 5 | 0.933 | Yes |

**Result:** 5/5 intervals met the target; mean 0.9904 s, minimum 0.933 s. This establishes the behavior of the observed normal run, not the behavior of all future requests or retry paths.

### Metadata validation edge cases

The user ran a separate `test_metadata.py` exercise using controlled dictionaries. Four cases behaved as expected:

| `subtype` | `subname` | Observed outcome |
|---|---|---|
| `host\|country` | `Bacillus\|USA` | Accepted; host and country paired |
| `host\|country` | `Bacillus` | Rejected; unequal lengths |
| `host\|` | `Bacillus\|USA` | Rejected; empty key |
| `host\|country` | `Bacillus\|` | Accepted; host retained, country empty |

These are isolated edge-case checks, not evidence that the complete acquisition pipeline has passed an automated regression suite. Duplicate qualifier keys, whitespace-only keys, preexisting host fields, absent host evidence, and malformed response types remain considerations for later validation.

### Exploratory Retrieval Results

Search: `Bacillus phage` in `nuccore`; `retmax=5`. The exploratory ESearch response reported 1,665 matching records. This count does not represent validated or unique eligible genomes.

| Accession | Phage | Reported length (bp) | Reported host |
|---|---|---:|---|
| QB260929.1 | PJNB067 | 14,019 | Bacillus subtilis |
| QB260928.1 | PJNB066 | 14,179 | Bacillus subtilis |
| QB260927.1 | PJNB065 | 19,298 | Bacillus subtilis |
| QB260926.1 | PJNB064 | 37,366 | Bacillus subtilis |
| QB260925.1 | PJNB063 | 42,958 | Bacillus subtilis |

**Original exploratory result (December 4 checkpoint):** Five candidate metadata records were successfully retrieved and standardized. All five were reported as complete but flagged `UNVERIFIED` in their titles. A later session described four of five records as flagged; the underlying later raw titles have not been reconciled with the original snapshot. Preserve the original result as historical and verify the later record identities/titles before reporting a revised count. No sequences have been downloaded or independently validated, and no records have been approved for model training.

## Next Steps

- [x] Establish initial NCBI API integration.
- [x] Retrieve candidate record identifiers using ESearch.
- [x] Retrieve and standardize metadata using ESummary.
- [x] Implement multi-record retrieval and storage in a list of dictionaries.
- [x] Correct and verify API rate limiting for the normal sequential prototype.
- [x] Exercise metadata structure validation using four isolated edge cases.
- [ ] Reverify missing-field and metadata structure handling in the production acquisition script.
- [ ] Finish the bounded retry loop, timeout, retry delay, and exhausted-retry handling.
- [ ] Distinguish retryable HTTP failures, permanent failures, request exceptions, invalid JSON, and empty search results; verify all failure paths.
- [ ] Preserve original record metadata and separate the organism name from the title.
- [ ] Define a reproducible acquisition method and final metadata schema.
- [ ] Establish scientifically justified inclusion and exclusion criteria in accordance with EXP-001.
- [ ] Evaluate batch retrieval and acquire candidate genomic sequences and metadata for both host genera.
- [ ] Validate genome quality and host-genus labels, preserve source provenance, and document curation decisions.
- [ ] Develop automated acquisition tests and prepare the candidate dataset for M4.3.

**Verification boundary:** The latest local file, commit history and issue status have not been freshly inspected for this update. The notes distinguish user-reported executions, isolated tests, draft code and proposed work. No new repository changes or live API tests were performed while preparing these notes.