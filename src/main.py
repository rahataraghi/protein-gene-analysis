import os
import logging

import gene_service
import protein_service
from utils import setup_logger


def main():
    setup_logger()

    accessions = ["Q8N726", "O00255", "P69905", "Q9Y261"]

    logging.info("Starting protein and gene analysis workflow")

    protein_df = protein_service.get_protein_information(accessions)
    protein_with_ids_df = gene_service.get_ensembl_gene_ids(protein_df)

    ensembl_gene_ids = protein_with_ids_df["Ensembl Gene ID"].dropna().tolist()
    gene_details_df = gene_service.get_gene_data(ensembl_gene_ids)

    final_df = protein_with_ids_df.merge(
        gene_details_df,
        on="Ensembl Gene ID",
        how="left"
    )

    os.makedirs("output", exist_ok=True)

    output_file = "output/protein_gene_analysis.xlsx"
    final_df.to_excel(output_file, index=False)

    logging.info(f"Excel file saved successfully: {output_file}")
    print(final_df)


if __name__ == "__main__":
    main()

