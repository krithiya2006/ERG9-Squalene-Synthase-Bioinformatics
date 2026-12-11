
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TABLES = ROOT / "results" / "tables"
FIGURES = ROOT / "results" / "figures"

TABLES.mkdir(parents=True, exist_ok=True)
FIGURES.mkdir(parents=True, exist_ok=True)

pdb_file = DATA / "ERG9_alphafold.pdb"

if not pdb_file.exists():
    raise FileNotFoundError(
        f"Cannot find {pdb_file}. Check the PDB filename and location."
    )

# Extract C-alpha atom confidence values from PDB B-factor column
residues = {}

with open(pdb_file, "r") as file:
    for line in file:
        if not line.startswith("ATOM"):
            continue

        atom_name = line[12:16].strip()
        chain = line[21].strip()
        
        if atom_name != "CA" or chain != "A":
            continue

        residue_number = line[22:26].strip()
        insertion_code = line[26].strip()
        residue_name = line[17:20].strip()
        confidence = float(line[60:66].strip())

        key = (chain, residue_number, insertion_code)

        residues[key] = {
            "Residue": residue_name,
            "Position": int(residue_number),
            "pLDDT": confidence
        }

df = pd.DataFrame(list(residues.values()))

if df.empty:
    raise ValueError(
        "No C-alpha atoms found in chain A. Check the PDB file."
    )

df = df.sort_values("Position")

# Classify confidence
def classify(score):
    if score >= 90:
        return "Very high"
    elif score >= 70:
        return "Confident"
    elif score >= 50:
        return "Low"
    return "Very low"

df["Confidence_Category"] = df["pLDDT"].apply(classify)

# Save residue-level results
output_csv = TABLES / "ERG9_residue_confidence.csv"
df.to_csv(output_csv, index=False)

# Print summary
print("ERG9 ALPHAFOLD CONFIDENCE ANALYSIS")
print("---------------------------------")
print("Residues analysed:", len(df))
print("Average pLDDT:", round(df["pLDDT"].mean(), 2))
print("Minimum pLDDT:", round(df["pLDDT"].min(), 2))
print("Maximum pLDDT:", round(df["pLDDT"].max(), 2))

print("\nConfidence category counts:")
print(df["Confidence_Category"].value_counts().reindex(
    ["Very high", "Confident", "Low", "Very low"],
    fill_value=0
))

# Plot confidence across the protein sequence
plt.figure(figsize=(12, 5))
plt.plot(df["Position"], df["pLDDT"])
plt.axhline(90, linestyle="--", label="Very high threshold")
plt.axhline(70, linestyle="--", label="Confident threshold")
plt.axhline(50, linestyle="--", label="Low threshold")

plt.xlabel("Amino Acid Position")
plt.ylabel("pLDDT Confidence Score")
plt.title("AlphaFold Confidence Profile of Yeast ERG9")
plt.ylim(0, 105)
plt.legend()
plt.tight_layout()

output_image = FIGURES / "ERG9_pLDDT_confidence.png"
plt.savefig(output_image, dpi=300)
plt.close()

print("\nSaved:", output_csv)
print("Saved:", output_image)
print("\nConfidence analysis completed!")
