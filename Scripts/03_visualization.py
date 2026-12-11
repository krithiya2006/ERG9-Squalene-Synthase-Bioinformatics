
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from Bio.SeqUtils.ProtParam import ProteinAnalysis
from Bio.SeqUtils import ProtParamData

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TABLES = ROOT / "results" / "tables"
FIGURES = ROOT / "results" / "figures"

FIGURES.mkdir(parents=True, exist_ok=True)

# Load sequence and composition data
fasta_file = DATA / "ERG9.fasta"

with open(fasta_file, "r") as file:
    lines = file.readlines()

sequence = "".join(
    line.strip() for line in lines if not line.startswith(">")
).upper()

protein = ProteinAnalysis(sequence)

composition = pd.read_csv(
    TABLES / "ERG9_amino_acid_composition.csv"
)

# Graph 1: Amino acid composition
top_10 = composition.head(10)

plt.figure(figsize=(10, 6))
plt.bar(top_10["Amino_Acid"], top_10["Count"])
plt.title("Top 10 Amino Acids in Yeast ERG9")
plt.xlabel("Amino Acid")
plt.ylabel("Residue Count")
plt.tight_layout()
plt.savefig(FIGURES / "ERG9_amino_acid_composition.png", dpi=300)
plt.close()

# Graph 2: Hydropathy profile
hydropathy = protein.protein_scale(
    ProtParamData.kd, 9, edge=1.0
)

hydropathy_df = pd.DataFrame({
    "Position": range(1, len(hydropathy) + 1),
    "Hydropathy_Score": hydropathy
})

hydropathy_df.to_csv(
    TABLES / "ERG9_hydropathy.csv",
    index=False
)

plt.figure(figsize=(12, 5))
plt.plot(
    hydropathy_df["Position"],
    hydropathy_df["Hydropathy_Score"]
)
plt.axhline(0, linestyle="--")
plt.title("ERG9 Protein Hydropathy Profile")
plt.xlabel("Sequence Position")
plt.ylabel("Average Hydropathy Score")
plt.tight_layout()
plt.savefig(FIGURES / "ERG9_hydropathy_profile.png", dpi=300)
plt.close()

# Graph 3: Simplified amino acid groups
groups = {
    "Hydrophobic": "AVILMFWY",
    "Polar": "STNQCGP",
    "Charged": "DEKRH"
}

group_counts = {
    group: sum(sequence.count(aa) for aa in residues)
    for group, residues in groups.items()
}

plt.figure(figsize=(8, 5))
plt.bar(group_counts.keys(), group_counts.values())
plt.title("ERG9 Amino Acid Group Distribution")
plt.xlabel("Amino Acid Group")
plt.ylabel("Residue Count")
plt.tight_layout()
plt.savefig(FIGURES / "ERG9_amino_acid_groups.png", dpi=300)
plt.close()

print("All visualizations generated successfully!")

print("\nSaved figures:")
for file in FIGURES.glob("*.png"):
    print(file.name)

print("\nSaved hydropathy table:")
print(TABLES / "ERG9_hydropathy.csv")
