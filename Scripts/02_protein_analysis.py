
from pathlib import Path
from Bio.SeqUtils.ProtParam import ProteinAnalysis
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TABLES = ROOT / "results" / "tables"
TABLES.mkdir(parents=True, exist_ok=True)

# Read FASTA without using Bio.SeqIO
fasta_file = DATA / "ERG9.fasta"

with open(fasta_file, "r") as file:
    lines = file.readlines()

sequence = "".join(
    line.strip()
    for line in lines
    if not line.startswith(">")
).upper()

valid_amino_acids = set("ACDEFGHIKLMNPQRSTVWY")

if not sequence or not set(sequence).issubset(valid_amino_acids):
    raise ValueError("Invalid protein sequence!")

print("Sequence length:", len(sequence))

# Calculate protein properties
protein = ProteinAnalysis(sequence)

properties = {
    "Protein": "ERG9 Squalene Synthase",
    "Accession": "P29704",
    "Organism": "Saccharomyces cerevisiae",
    "Sequence_Length": len(sequence),
    "Molecular_Weight_Da": protein.molecular_weight(),
    "Theoretical_pI": protein.isoelectric_point(),
    "Instability_Index": protein.instability_index(),
    "GRAVY": protein.gravy(),
    "Aromaticity": protein.aromaticity()
}

properties_df = pd.DataFrame([properties])
properties_df.to_csv(
    TABLES / "ERG9_protein_properties.csv",
    index=False
)

# Amino acid composition
counts = protein.count_amino_acids()

composition = pd.DataFrame([
    {
        "Amino_Acid": aa,
        "Count": counts[aa],
        "Percentage": counts[aa] / len(sequence) * 100
    }
    for aa in sorted(counts)
])

composition = composition.sort_values(
    by="Count",
    ascending=False
)

composition.to_csv(
    TABLES / "ERG9_amino_acid_composition.csv",
    index=False
)

print("\nPROTEIN PROPERTIES")
print(properties_df.to_string(index=False))

print("\nAMINO ACID COMPOSITION")
print(composition.to_string(index=False))

print("\nAnalysis completed successfully!")
