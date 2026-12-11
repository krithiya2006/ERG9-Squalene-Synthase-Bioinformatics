
import requests
from pathlib import Path

# Locate the main project folder
ROOT = Path(__file__).resolve().parents[1]

# Create the data folder if it does not exist
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

# UniProt accession number
accession = "P29704"

# UniProt FASTA download URL
url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"

# Download protein sequence
response = requests.get(url, timeout=30)
response.raise_for_status()

fasta_data = response.text

# Save the FASTA file
output_file = DATA / "ERG9.fasta"
output_file.write_text(fasta_data, encoding="utf-8")

print("ERG9 sequence downloaded successfully!")
print("Saved location:", output_file)

print("\nFASTA preview:")
print(fasta_data[:300])
