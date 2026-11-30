# BHAGE Research Experiments

## EXP-001 — Host-Genus Prediction v0.1

**Milestone:** M4  
**Initiated:** November 27, 2026  
**Last updated:** November 30, 2026  
**Status:** Research design established; data acquisition pending.

### Research Question

Can GC content and genome length be used to predict a bacteriophage's associated bacterial host genus?

### Hypothesis

I hypothesize that GC content and genome length can be used to predict a bacteriophage's associated bacterial host genus due to evolutionary adaptation. Over multiple generations, interactions between bacteriophages and their bacterial hosts may influence phage genomic characteristics, producing distinguishable patterns associated with different host genera.

### Biological Rationale

Bacteriophages depend on bacterial hosts for reproduction. Evolutionary adaptation to the host's cellular environment may influence phage genomic composition.

Existing research has identified a strong positive correlation between the GC content of bacteriophages and their respective hosts.

Genome length will be investigated as an additional predictive feature. Its contribution to classification remains unestablished.

### Host-Genus Selection

The following bacterial genera were selected for the initial proof-of-concept experiment:

| Host genus | NCBI TaxID | Classification label |
|---|---:|---|
| Bacillus | 1386 | 0 |
| Streptomyces | 1883 | 1 |

These genera were selected due to their contrasting bacterial genomic compositions and the preliminary availability of associated phage genomes.

### Preliminary Data Availability

**Source:** NCBI Virus  
**Search date:** November 30, 2026

Applied filters:

- Host genus: Bacillus or Streptomyces, searched separately.
- Sequence type: Nucleotide.
- Nucleotide completeness: Complete.
- Maximum ambiguous characters: 0.
- Sequence length: Unrestricted.

| Host genus | Candidate records | Target curated genomes |
|---|---:|---:|
| Bacillus | 591 | 50 |
| Streptomyces | 590 | 50 |
| Total | 1,181 | 100 |

These counts represent preliminary database results, not validated or independently confirmed eligible genomes.

### Dataset Inclusion and Exclusion Criteria

**Inclusion:**

- Documented association with one of the two selected bacterial genera.
- Complete DNA genome.
- Sequence composed exclusively of canonical DNA nucleotides (A, T, G, C).
- Traceable accession number and version.
- Sufficient host metadata.

**Exclusion:**

- Unknown, conflicting, or ambiguous host labels.
- Associations with both target genera that cannot be assigned an unambiguous label.
- Incomplete genomes or isolated genome segments.
- Ambiguous nucleotides.
- Duplicate genomes.
- Hosts outside the selected genera.

Closely related genomes will be identified and grouped during dataset construction to reduce data leakage.

### Data Provenance

The following information will be preserved for each genome:

- Phage name.
- Accession number and version.
- Original documented host.
- Normalized host-genus label.
- Host association evidence.
- Data source.
- Retrieval date.
- Genome completeness.
- DNA sequence.

### Feature Selection

| Feature | Unit |
|---|---|
| GC content | Fraction (0–1) |
| Genome length | Base pairs (bp) |

Features will be extracted using BHAGE's existing genome analysis modules.

Nucleotide ambiguity will be used for quality control rather than as a predictive feature.

### Experimental Methodology

- Learning approach: Supervised binary classification.
- Algorithm: Logistic regression.
- Target dataset size: 100 genomes, subject to curation.
- Target class distribution: Approximately 50/50.
- Training/testing split: Approximately 80/20.
- Evaluation strategy: Group-aware splitting to reduce related-genome leakage.
- Reference model: Majority-class baseline.
- Preprocessing: Feature scaling fitted exclusively on training data.

The held-out testing dataset will not be used during training or model selection.

### Evaluation Metrics

- Accuracy.
- Balanced accuracy.
- Confusion matrix.
- Per-class recall.
- Class support.

Where feasible, GC-only, genome-length-only, and combined-feature models will be compared using the same evaluation protocol.

### Limitations

- Small dataset size.
- Restricted to two bacterial host genera.
- Potential host metadata inaccuracies.
- Potential evolutionary relatedness between genomes.
- Selection of contrasting host genera may simplify classification.
- Genomic composition alone may not sufficiently characterize host associations.
- Computational predictions do not establish experimentally verified infection or complete host range.

### Results

Pending data acquisition, model training, and evaluation.

### Conclusion

Pending experimental results.

### References

1. Simón, D., Cristina, J., & Musto, H. (2021). Nucleotide Composition and Codon Usage Across Viruses and Their Respective Hosts. Frontiers in Microbiology. https://doi.org/10.3389/fmicb.2021.646300
2. NCBI Virus. https://www.ncbi.nlm.nih.gov/labs/virus/vssi/
3. NCBI Virus Help Documentation. https://www.ncbi.nlm.nih.gov/virus/vssi/docs/help/