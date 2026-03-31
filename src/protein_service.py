import logging

import pandas as pd
import requests


def fetch_single_protein(accession: str):
    url = f"https://www.ebi.ac.uk/proteins/api/proteins/{accession}"
    headers = {"Accept": "application/json"}

    try:
        logging.info(f"Fetching protein data for {accession}")
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()

        result = {
            "Protein Accession": data.get("accession"),
            "Protein Name": data.get("protein", {}).get("recommendedName", {}).get("fullName", {}).get("value"),
            "Gene": (
                data.get("gene", [{}])[0].get("name", {}).get("value")
                if data.get("gene")
                else None
            ),
            "Organism (Scientific)": data.get("organism", {}).get("names", [{}])[0].get("value")
            if data.get("organism", {}).get("names")
            else None,
            "Organism (Common)": None,
            "Molecular Weight": data.get("sequence", {}).get("mass"),
        }

        organism_names = data.get("organism", {}).get("names", [])
        for name_entry in organism_names:
            if name_entry.get("type") == "common":
                result["Organism (Common)"] = name_entry.get("value")

        return result

    except requests.RequestException as e:
        logging.error(f"Error fetching protein {accession}: {e}")
        return {
            "Protein Accession": accession,
            "Protein Name": None,
            "Gene": None,
            "Organism (Scientific)": None,
            "Organism (Common)": None,
            "Molecular Weight": None,
        }


def get_protein_information(accessions: list[str]) -> pd.DataFrame:
    protein_records = []

    for accession in accessions:
        protein_info = fetch_single_protein(accession)
        protein_records.append(protein_info)

    return pd.DataFrame(protein_records)