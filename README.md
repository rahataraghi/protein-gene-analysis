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

Setup
Clone the repository or download the project.
Create and activate a virtual environment.
Install the required packages.

python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt


Run the project:

python src/main.py

Output:

The final Excel file will be saved here:
output/protein_gene_analysis.xlsx

APIs used
EBI Proteins API
Ensembl REST API


---

```bash id="pbe4pr"
git status
git add .
git commit -m "Implement API integration workflow with logging and README"