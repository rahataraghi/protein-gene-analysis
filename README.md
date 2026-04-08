# Protein Gene Analysis

This project retrieves protein information from the UniProt/EBI Proteins API and gene-related information from the Ensembl REST API.

## Features

- Fetches protein information for a list of UniProt accessions
- Extracts protein metadata such as name, gene, organism, and molecular weight
- Retrieves Ensembl Gene IDs for the corresponding genes
- Uses a POST request to fetch additional gene details
- Merges all results into a single pandas DataFrame
- Saves the final result as an Excel file

## Project Structure

```text
protein-gene-analysis/
├── src/
│   ├── main.py
│   ├── protein_service.py
│   ├── gene_service.py
│   └── utils.py
├── output/
├── requirements.txt
├── README.md
└── .gitignore

## Setup

1. Clone the repository or download the project.
2. Create and activate a virtual environment.
3. Install the required packages.

### Windows PowerShell

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the project

```bash
python src/main.py
```

## Output

The final Excel file will be saved here:

```text
output/protein_gene_analysis.xlsx
```

## APIs used

- EBI Proteins API
- Ensembl REST API