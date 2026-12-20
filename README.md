Gene-to-Protein Explorer

A Python-based bioinformatics project exploring the relationship between a human gene, its mRNA transcript, and its protein product using real biological database records.

Project Overview

This project analyses the human HBB gene, which encodes the beta-globin subunit of haemoglobin.

Using Biopython and biological data from NCBI and UniProt, the project:

- Retrieves and analyses an HBB mRNA sequence.
- Calculates nucleotide composition and GC content.
- Identifies the coding sequence (CDS).
- Translates the CDS into a protein sequence.
- Compares the translated sequence with the NCBI reference protein.
- Retrieves UniProt protein annotations.
- Explores sequence variants, binding sites and structural regions.

Biological Data

Database| Accession / ID| Record
NCBI RefSeq| NM_000518.5| HBB mRNA
NCBI RefSeq| NP_000509.1| Beta-globin protein
UniProt| P68871| Hemoglobin subunit beta

Tools and Libraries

- Python
- Biopython
- NCBI Entrez
- UniProt

Installation

Clone the repository:

git clone https://github.com/badhmesh2-gif/Gene-to-Protein--Explorer.git
cd Gene-to-Protein-Explorer

Create and activate a virtual environment:

python -m venv .venv
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Running the Project

python src/gene_to_protein.py

Key Findings

- HBB mRNA sequence length: 628 nucleotides.
- GC content: approximately 51.27%.
- CDS length: 444 nucleotides.
- Translated beta-globin protein length: 147 amino acids.
- The translated sequence matched the NCBI reference protein sequence.

Learning Objectives

This project explores practical bioinformatics workflows, including biological database retrieval, sequence analysis, translation, annotation interpretation and computational validation.

Data Sources

- "NCBI" (https://www.ncbi.nlm.nih.gov/)
- "UniProt" (https://www.uniprot.org/)
