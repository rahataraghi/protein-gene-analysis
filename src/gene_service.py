import logging

import pandas as pd
import requests


def format_species_name(scientific_name: str) -> str:
    return scientific_name.lower().replace(" ", "_")


def fetch_ensembl_gene_id(species: str, gene: str):
    url = f"https://rest.ensembl.org/xrefs/symbol/{species}/{gene}"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()

        if not data:
            logging.warning(f"No Ensembl Gene ID found for gene {gene} in {species}")
            return None

        for entry in data:
            if entry.get("type") == "gene":
                return entry.get("id")

        return data[0].get("id")

    except requests.RequestException as e:
        logging.error(f"Error fetching Ensembl ID for gene {gene}: {e}")
        return None


def get_ensembl_gene_ids(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    ensembl_ids = []

    for _, row in df.iterrows():
        scientific_name = row["Organism (Scientific)"]
        gene = row["Gene"]

        if not scientific_name or not gene:
            ensembl_ids.append(None)
            continue

        species = format_species_name(scientific_name)
        logging.info(f"Fetching Ensembl Gene ID for {gene} in {species}")
        ensembl_id = fetch_ensembl_gene_id(species, gene)
        ensembl_ids.append(ensembl_id)

    df["Ensembl Gene ID"] = ensembl_ids
    return df


def fetch_gene_details(ensembl_gene_ids: list[str]) -> dict:
    url = "https://rest.ensembl.org/lookup/id"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    payload = {"ids": ensembl_gene_ids}

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()


def get_gene_data(ensembl_gene_ids: list[str]) -> pd.DataFrame:
    try:
        data = fetch_gene_details(ensembl_gene_ids)
        records = []

        for gene_id in ensembl_gene_ids:
            gene_info = data.get(gene_id, {})
            records.append(
                {
                    "Ensembl Gene ID": gene_id,
                    "Description": gene_info.get("description"),
                    "Seq Region Name": gene_info.get("seq_region_name"),
                }
            )

        return pd.DataFrame(records)

    except requests.RequestException as e:
        logging.error(f"Error fetching gene details: {e}")
        return pd.DataFrame(
            columns=["Ensembl Gene ID", "Description", "Seq Region Name"]
        )